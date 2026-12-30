******************************
ROMT_two_newest
******************************

ROMT + only the two newest stable versions


Fork note
=========

This repository is a modified fork of the original ROMT project
(https://github.com/drmikehenry/romt).  Romt was taken as a base
and lightly changed for my own needs: the crates.io mirror now
keeps only the two newest stable versions of each crate instead
of the full mirror.  See the "Mirror contents" section below for
details in several languages.

Заметка о форке
===============

Этот репозиторий — изменённый форк исходного проекта ROMT
(https://github.com/drmikehenry/romt).  Romt взят за основу
и немного переделан под мои хотелки: зеркалирование crates.io
теперь хранит только две новейшие стабильные версии каждого
крейта вместо полного зеркала.  Подробности — в секции
"Mirror contents" ниже, на нескольких языках.


About
=====

ROMT_two_newest (Rust Offline Mirror Tool) aids in using the Rust
programming language in an offline context.  Instructions and
tooling are provided for:

- Mirroring of Rust ecosystem artifacts:

  - Toolchains (Rustc, Cargo, libraries, etc.)
  - Rustup (toolchain multiplexer)
  - Crates.io (community-supplied crates) with "sparse" index
    support.

- Incremental artifact downloading (with a configurable number of
  simultaneous download jobs).

- Incremental artifact transfer to offline network.

- Artifact serving in offline context (offline computer,
  disconnected network).


Mirror contents
===============

**EN**

This mirror contains only the two newest stable
versions of each crate. For builds pinned to
older versions (Cargo.lock), use a machine with
network access.

**RU**

В зеркале хранятся только две новейшие стабильные
версии каждого крейта. Для сборок со старыми
закреплёнными версиями (Cargo.lock) используйте
машину с доступом к сети.

**ZH**

本镜像仅包含每个 crate 最新的两个稳定版本。
如需按旧版本锁定文件（Cargo.lock）进行构建，
请使用可访问网络的机器。

**ES**

Este espejo contiene solo las dos versiones
estables más recientes de cada crate. Para
compilaciones fijadas a versiones antiguas
(Cargo.lock), use una máquina con acceso a la red.

**PT**

Este espelho contém apenas as duas versões
estáveis mais recentes de cada crate. Para
builds fixados em versões antigas (Cargo.lock),
use uma máquina com acesso à rede.


**FR**

Ce miroir ne contient que les deux versions
stables les plus récentes de chaque crate.
Pour les builds épinglés à d'anciennes versions
(Cargo.lock), utilisez une machine avec accès
au réseau.

**JA**

このミラーには、各 crate の最新の安定版が
2つだけ含まれています。古いバージョンに
固定された (Cargo.lock) ビルドには、ネットワーク
に接続できるマシンを使用してください。

**DE**

Dieser Spiegel enthält nur die zwei neuesten
stabilen Versionen jedes Crates. Für Builds mit
älteren, festgelegten Versionen (Cargo.lock)
verwenden Sie einen Rechner mit Netzzugang.

**KO**

이 미러에는 각 crate의 최신 안정 버전 두 개만
포함되어 있습니다. 이전 버전으로 고정된
(Cargo.lock) 빌드에는 네트워크에 접속 가능한
컴퓨터를 사용하세요.
