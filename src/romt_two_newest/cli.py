import argparse
import importlib.metadata
import sys
import typing as T

import exceptiongroup

import romt_two_newest.crate
import romt_two_newest.rustup
import romt_two_newest.serve
import romt_two_newest.toolchain
from romt_two_newest import common, error

project_name = "romt_two_newest"

description = """\
Rust Offline Mirror Tool
"""

epilog = """\
See ``{project_name} --readme`` for more details.
""".format(project_name=project_name)


# For Python 3.10+.
# This fails on Python 3.8 and 3.9 for `pip install`.
# It works, however, for PyInstaller builds for Python 3.8+.
def readme_from_importlib() -> str:
    meta = importlib.metadata.metadata("romt_two_newest")
    text = meta["Description"] or ""
    return text.strip()


# Required on Python 3.8 and 3.9 for `pip install`.
def readme_from_pkg_resources() -> str:
    import email
    import textwrap

    try:
        # `pkg_resources` comes from `setuptools` which might not be installed.
        # It is also deprecated. so we squelch warnings during import.
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            import pkg_resources
    except ImportError:
        return ""

    try:
        dist = pkg_resources.get_distribution(project_name)
        meta = dist.get_metadata(dist.PKG_INFO)
    except (pkg_resources.DistributionNotFound, FileNotFoundError):
        return ""
    msg = email.message_from_string(meta)
    desc = msg.get("Description", "").strip()
    if not desc and not msg.is_multipart():
        desc = str(msg.get_payload()).strip()
    if "\n" in desc:
        first, rest = desc.split("\n", 1)
        desc = "\n".join([first, textwrap.dedent(rest)])
    return desc


def readme() -> None:
    desc = readme_from_importlib()
    if not desc:
        desc = readme_from_pkg_resources()
    if not desc:
        desc = "README.rst is not available."
    common.iprint(desc)


def add_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="verbose output",
    )

    parser.add_argument(
        "-q",
        "--quiet",
        action="count",
        default=0,
        help="quiet output",
    )

    parser.add_argument(
        "--num-jobs",
        "-j",
        type=int,
        default=4,
        action="store",
        help="number of simultaneous download jobs (default %(default)s)",
    )

    parser.add_argument(
        "--timeout",
        type=int,
        dest="timeout_seconds",
        default=60,
        action="store",
        help="download timeout seconds (default %(default)s; 0 => no timeout)",
    )


def make_parser() -> argparse.ArgumentParser:
    romt_two_newest_version = importlib.metadata.version("romt_two_newest")

    common_parser = argparse.ArgumentParser(add_help=False)
    add_common_arguments(common_parser)

    parser = argparse.ArgumentParser(
        description=description,
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--version", action="version", version="%(prog)s " + romt_two_newest_version
    )

    parser.add_argument(
        "--readme",
        action="store_true",
        help="display README.rst",
    )

    subparsers = parser.add_subparsers(dest="subparser_name", help="OPERATION")

    crate_parser = subparsers.add_parser(
        "crate",
        help=romt_two_newest.crate.description,
        description=romt_two_newest.crate.description,
        epilog=romt_two_newest.crate.epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[common_parser],
    )

    romt_two_newest.crate.add_arguments(crate_parser)

    rustup_parser = subparsers.add_parser(
        "rustup",
        help=romt_two_newest.rustup.description,
        description=romt_two_newest.rustup.description,
        epilog=romt_two_newest.rustup.epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[common_parser],
    )

    romt_two_newest.rustup.add_arguments(rustup_parser)

    toolchain_parser = subparsers.add_parser(
        "toolchain",
        help=romt_two_newest.toolchain.description,
        description=romt_two_newest.toolchain.description,
        epilog=romt_two_newest.toolchain.epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[common_parser],
    )

    romt_two_newest.toolchain.add_arguments(toolchain_parser)

    serve_parser = subparsers.add_parser(
        "serve",
        help=romt_two_newest.serve.description,
        description=romt_two_newest.serve.description,
        epilog=romt_two_newest.serve.epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[common_parser],
    )

    romt_two_newest.serve.add_arguments(serve_parser)

    return parser


def run_inner(sys_args: T.Optional[T.List[str]] = None) -> None:
    parser = make_parser()
    args = parser.parse_args(args=sys_args)
    if args.readme:
        readme()
        return
    cmd = args.subparser_name
    if cmd is None:
        raise error.UsageError("missing OPERATION (try --help)")

    common.set_max_verbosity(common.VERBOSITY_INFO + args.verbose - args.quiet)

    if cmd == "crate":
        romt_two_newest.crate.Main(args).run()
    elif cmd == "rustup":
        romt_two_newest.rustup.Main(args).run()
    elif cmd == "toolchain":
        romt_two_newest.toolchain.Main(args).run()
    elif cmd == "serve":
        romt_two_newest.serve.Main(args).run()


def run(sys_args: T.Optional[T.List[str]] = None) -> int:
    exit_status = 0

    def handle_errors(excgroup: exceptiongroup.BaseExceptionGroup) -> None:
        nonlocal exit_status
        for e in excgroup.exceptions:
            common.eprint(e)
        exit_status = 1

    def handle_keyboard_interrupt(
        excgroup: exceptiongroup.BaseExceptionGroup,
    ) -> None:
        nonlocal exit_status
        common.eprint("Keyboard interrupt")
        exit_status = 130

    with exceptiongroup.catch(
        {
            error.Error: handle_errors,
            KeyboardInterrupt: handle_keyboard_interrupt,
        }
    ):
        run_inner(sys_args)

    return exit_status


def main() -> None:
    sys.exit(run())


if __name__ == "__main__":
    main()
