# VST Environment for Linux

> **Cubase test build (v0.1.173-cubase.6).** This branch is a test build of the
> Cubase 14–16 fixes, not an official vstenv release. To try it, download
> `vstenv.flatpak` from the
> [v0.1.173-cubase.6 release](https://github.com/adamdelman/vstenv/releases/tag/v0.1.173-cubase.6)
> and install it:
>
> ```sh
> flatpak install --user vstenv.flatpak
> ```
>
> It replaces an installed vstenv with the same app id. To go back, install the official build again.
> See [How this build is made](#how-this-build-is-made).

**Use your Windows plugins and instruments in Linux music software.**

VST Environment (vstenv) installs Windows plugins and makes them show up in your
Linux DAW or plugin host (REAPER, Bitwig, Ardour,
[StageRig](https://github.com/dguedry/stagerig) and others) like any other plugin. It can
install them from a vendor's own app, like Native Access, or from a plain
installer you downloaded. It sets up and repairs the Windows compatibility layer
(Wine) for you, along with the many fixes plugins need under it, so you never
have to deal with it yourself.

It works with Native Instruments, IK Multimedia, Steinberg, KORG, Arturia,
iZotope, Softube, Audio Modeling, Minimal Audio, Orchestral Tools, Spitfire
Audio, Roland, FabFilter, Soundtoys, Valhalla, Xfer and more. See [What works](#what-works).

VST Environment is an independent, unofficial project. It isn't associated
with, endorsed by or supported by any of the companies whose software it
installs; it just helps their customers use the products they've bought on
Linux. If something doesn't work here, please [tell us](https://github.com/dguedry/vstenv/issues),
not the vendor's support. Product names and trademarks belong to their owners.

| Your plugins and what was installed | Windows programs: run, uninstall, troubleshoot |
|---|---|
| ![Plugins tab](data/screenshots/plugins.png) | ![Programs tab](data/screenshots/programs.png) |

| Install: vendor stores and any installer | Health: every check, with its fix |
|---|---|
| ![Install tab](data/screenshots/install.png) | ![Health tab](data/screenshots/health.png) |

**Contents:** [Install](#install) ·
[First start](#first-start) ·
[Installing your plugins](#installing-your-plugins) ·
[Using plugins in your DAW](#using-plugins-in-your-daw) ·
[When something doesn't work](#when-something-doesnt-work) ·
[What works](#what-works) ·
[Removing things and starting over](#removing-things-and-starting-over) ·
[Your files and disk space](#your-files-and-disk-space) ·
[Linux versions and desktops](#linux-versions-and-desktops) ·
[Questions](#questions)

> **Cubase 14 fixes: test build.** This branch combines the fixes proposed in
> [dguedry/vstenv#24–#36](https://github.com/dguedry/vstenv/pulls?q=is%3Apr+author%3Aadamdelman).
> It needs no compiling:
>
> ```sh
> curl -LO https://github.com/adamdelman/vstenv/releases/download/v0.1.173-cubase.6/vstenv.flatpak
> flatpak install --user vstenv.flatpak
> ```
>
> It replaces an installed VST Environment. The app downloads the patched Wine
> files from this fork's release when it first starts. To go back, install the
> official app again as shown below.

## Install

You need Flatpak, which most Linux systems already have. If yours doesn't, see
[flatpak.org/setup](https://flatpak.org/setup/).

Open a terminal and paste these two lines:

```sh
flatpak remote-add --if-not-exists --user vstenv https://dguedry.github.io/vstenv/vstenv.flatpakrepo
flatpak install --user vstenv io.github.dguedry.vstenv
```

Then open **VST Environment** from your app menu (you'll find it under Audio or
Sound & Video). Updates arrive with your other Flatpak updates, or when you run
`flatpak update`.

<details>
<summary>Prefer a single file?</summary>

Download `vstenv.flatpak` from the
[latest release](https://github.com/dguedry/vstenv/releases/latest) and run
`flatpak install --user vstenv.flatpak` where you saved it. This copy does not
update itself; install the newer file again to update. The app needs the
Flathub remote for its runtime, which most systems already have.
</details>

## First start

The first time you open the app, it sets everything up by itself. This takes a
few minutes, once, and you can watch the progress on screen. It downloads its
own copy of Wine and creates the app's Windows folder: its own `C:` drive,
where your Windows programs and plugins will live. It also adds the fonts,
Windows runtimes and fixes plugins need. You don't need to install Wine or
anything else first, and nothing outside your home folder is changed.

The app has four tabs:

- **Plugins:** what you have installed, and the plugins your DAW can load.
- **Programs:** Windows programs, such as Kontakt's standalone version or a
  vendor's store app. Start them here; most also appear in your app menu.
- **Install:** vendor store apps, and **Install Windows software…** for anything
  you downloaded.
- **Health:** checks that everything is in order, and tells you how to fix what
  isn't.

## Installing your plugins

### Through a vendor's store app

Many companies install their products through their own app, such as Native
Access, IK Product Manager, Steinberg Download Assistant or Arturia Software
Center. On the **Install** tab:

1. Click **Get … from …** to open the vendor's download page, and download the
   app's Windows installer.
2. Click **Install Windows software…** and pick the file you downloaded. The app
   recognises it and installs it with the fixes it needs.
3. Click **Open …** and sign in. Install the products you want there, exactly as
   you would on Windows.

New plugins are made available to your DAW as they appear.

### From a file you downloaded

Click **Install Windows software…** on the **Install** tab and pick the file. You
can also right-click the file in your file manager and choose **Install with VST
Environment**. Any of these work:

- **An installer** (`.exe` or `.msi`). Its window opens, and you click through
  it as on Windows. If it asks where to put the plugin, keep the folder it
  suggests.
- **A `.zip` as you downloaded it**, with no need to unzip it first. If it holds
  an installer, that installer runs. If it holds the plugin files themselves
  (`.vst3`, `.clap` or `.dll`), the app copies them into place. Mac and 32-bit
  versions in the zip are skipped, and the app tells you which. A zip holding a
  large sound or content pack is unpacked into `~/.cache/vstenv` first; delete
  that copy once the install is done.
- **A single plugin file** (`.vst3`, `.clap` or `.dll`), or a folder holding
  plugins: use **Install plugins from a folder…** in the same menu.

When it's done, the plugins are ready for your DAW.

Where the right-click entry appears depends on your file manager:

| File manager | Where to find "Install with VST Environment" |
|---|---|
| Dolphin (KDE) or Nemo (Cinnamon) | right-click menu |
| Files (GNOME) | right-click → Scripts |
| Others | right-click → Open With → VST Environment |

## Using plugins in your DAW

Every Windows plugin you install is made available to your DAW automatically,
in these folders:

- `~/.vst3/yabridge` (VST3)
- `~/.clap/yabridge` (CLAP)
- `~/.vst/yabridge` (VST2)

Most Linux DAWs and hosts (REAPER, Bitwig, Ardour, Carla,
[StageRig](https://github.com/dguedry/stagerig)) already look in `~/.vst3` and
`~/.clap`. If yours doesn't list your plugins, add those folders in its plugin
settings and rescan. After installing something new while your DAW is open,
rescan its plugins.

VST Environment brings its own yabridge. If you also installed yabridge from
your distribution's packages, uninstall that package: your DAW may otherwise
load the other copy, which runs plugins with your system's Wine instead.
**Health** warns you when it finds one.

A plugin appears once for each format it comes in, so one with both VST2 and
VST3 versions shows up twice. If your DAW only loads VST3, plugins that only
come as VST2 won't appear in it.

The bridge between your DAW and Windows plugins is
[yabridge](https://github.com/robbert-vdh/yabridge), and the app installs and
manages it for you. For playing live, the sister project
[StageRig](https://github.com/dguedry/stagerig) is a performance host that
loads these plugins too.

## When something doesn't work

1. **Look at the Health tab.** It checks everything the app depends on and tells
   you how to fix what's wrong. ☰ → **Re-run setup / repair** fixes most
   problems and is always safe to run.
2. **A program or plugin that draws wrong, flickers or misbehaves:** click the
   gear button beside it (on the Programs tab, or beside a plugin on the Plugins
   tab). **Troubleshoot** offers a few settings to try, each with a line on when
   it helps. Change one at a time, press **Apply**, then start the program (or
   reload the plugin) and look. The dialog keeps a list of **what you have
   tried**: say **It helped** to keep a change, or **No, undo it** to put it
   back. **Share this recipe…** sends your fix to the community library. Recipes
   other people shared for the same program or plugin are listed there too,
   the most starred first. None is used unless you press **Use it**; if it
   works for you, give it a star so the next person knows which to trust. Sharing and starring sign you in once: with Google in your browser, or,
   without a Google account, with a six-digit code the library mails to your
   address. Nothing about you goes with a recipe but your first name.
3. **An installer that fails:** the app explains what went wrong where it can,
   and offers ways to run it again, with the most likely one first. A way that
   worked can be shared like a recipe; **Share this failure…** reports one that
   did not, as an issue on GitHub.
4. **Still stuck?** Click **Save a diagnostic report** on the Health tab, and
   [open an issue](https://github.com/dguedry/vstenv/issues) with it attached.
   The report leaves out your serial numbers, licence tokens and home folder path.

### Reporting a crash or bug

If a program crashes, hangs or draws wrong, run it once with debug logging,
make the problem happen, then save a report. Use the program's name as the
Programs tab shows it (part of the name is enough). Copy and paste these into a
terminal:

- **It crashes:**
  ```sh
  flatpak run --command=vstenv io.github.dguedry.vstenv run --debug "Cubase 14"
  ```
- **It hangs (stops responding):** start it as above. When it hangs, wait about
  20 seconds, then run this in a second terminal:
  ```sh
  flatpak run --command=vstenv io.github.dguedry.vstenv hang-dump
  ```
- **It draws wrong, or windows, menus or focus misbehave:** use
  `--debug=graphics` or `--debug=windows` in place of `--debug`
  (`--debug=dragdrop` for drag and drop, `--debug=loader` when it says a DLL
  is missing).

Close the program when you're done, then save the report:

```sh
flatpak run --command=vstenv io.github.dguedry.vstenv report
```

It writes `vstenv-report-<date>-<time>.tar.gz` to your home folder.
[Open an issue](https://github.com/dguedry/vstenv/issues) and attach it. The
report has the app's logs and the last debug run's logs, with serial numbers,
licence tokens and your home folder path removed, and a list of Cubase's crash
dumps. The dump files themselves are left out: a dump is a copy of the
program's memory and may hold your user name and anything it had open. If a
developer asks for one, add `--with-crash-dump` to the `report` command; the
newest dump is then included unchanged.

Known problems and what to do:

- **A store app's window stays white or black** (on some graphics drivers):
  switch on ☰ → **Software rendering for WebView2 apps**, then start the store
  app again.
- **On GNOME, a program starts but its window never appears**, and then no
  other Windows window appears either: this is a GNOME problem the app can't
  fix. Log out and back in.
- **SINE Player's sign-in fields don't show what you type.** The typing does
  work: click the email field, type your email, click the password field, type
  your password, then click Activate. Red text under the button tells you if
  you made a typo.
- **Clicks or dropouts at small ASIO buffer sizes:** your user needs real-time
  rights, which **Health** checks. Click **Health → Real-time audio** (or run
  `vstenv realtime enable`), enter your password, then log out and back in.
  If Health still says "not active yet", close every session of your user
  (or restart the computer). A buffer of 128 or more is safest.
- **32-bit plugins aren't supported.** Use the 64-bit version, which almost
  every current plugin has.

## What works

Support goes by vendor, not by plugin: once a vendor's store app and one of its
products work here, its other products almost always do too, because they share
the same installer, licensing and plugin technology. So this list names vendors,
not every plugin.

**Vendors with a store app.** Sign in, install and play in a DAW, as you would
on Windows:

| Vendor | Store app | Notes |
|---|---|---|
| Native Instruments | Native Access | Kontakt and its libraries, Komplete Kontrol, synths and effects |
| IK Multimedia | IK Product Manager | Plugin windows need a graphics driver with Vulkan, which most have |
| Steinberg | Steinberg Download Assistant | Cubase 14, instruments and their sound libraries. Cubase uses ASIO: see [Programs that only use ASIO](#programs-that-only-use-asio-cubase) |
| Arturia | Arturia Software Center | |
| iZotope | Product Portal | |
| Softube | Softube Central | |
| KORG | KORG Software Pass | |
| Audio Modeling | Software Center | The Center reports its installs as failed; the app finishes them and tells you |
| Minimal Audio | Minimal Hub | |
| Mercurial Tones | Mercurial Tones Hub | |
| Orchestral Tools | SINE Player | Sign-in fields don't show your typing (see above) |
| Spitfire Audio | Spitfire Audio app | |
| Roland | Roland Cloud Manager | |
| Rayzoon | Jamstix 4 Manager | |

**Vendors with plain installers.** Download the Windows installer and install
it from the **Install** tab: FabFilter, Soundtoys, Valhalla DSP and Xfer Records
work as they are, and so do most plugins that install this way. Plugins
protected by iLok work too.

**Standalone programs.** Gig Performer 5 works as a program of its own.

Tested mostly on Linux Mint 22.3 and Ubuntu 24.04. A vendor you use isn't
listed? It may well work: try it, and please
[report how it went](https://github.com/dguedry/vstenv/issues), either way.

## Removing things and starting over

- **Uninstall a program or plugin:** click the trash button beside it on the
  **Programs** tab. For Native Instruments products (Kontakt, Kontakt Player,
  libraries), use the trash button on the **Plugins** tab. Native Access then
  offers a clean **Install** again instead of **Repair**. Your licences stay on
  your account.
- **Start completely fresh:** ☰ → **Remove the environment…** deletes the app's
  Windows folder with everything installed in it. It also removes the plugins
  from your DAW's folders, and the app's menu and file manager entries. The next
  start sets everything up again.

Uninstalling the Flatpak alone does **not** remove the Windows folder, and
neither does deleting the app's data with `--delete-data`. Use **Remove the
environment…** first.

## Your files and disk space

| Folder | What is in it |
|---|---|
| `~/.local/share/vstenv/prefix` | The app's Windows folder (its `C:` drive): every program, plugin, library and sign-in. This is the big one, often tens of GB with sample libraries |
| `~/.local/share/vstenv` (the rest) | The app's Wine (about 1 GB), settings and logs |
| `~/.cache/vstenv` | Downloads. Safe to delete |
| `~/.vst3/yabridge`, `~/.clap/yabridge`, `~/.vst/yabridge` | Small links your DAW loads. Leave these where they are |
| `~/.local/share/yabridge`, `~/.config/yabridgectl` | The bridge (yabridge) and its settings |

Inside the Windows folder, the big parts are usually `drive_c/Program Files`
(programs and plugins), `drive_c/ProgramData` and
`drive_c/users/Public/Documents` (where Native Access puts libraries).

### Making plugins run faster

Linux 6.14 and later include a driver called ntsync that lets Wine run plugin
threads much more efficiently. Plugins with many threads, like Kontakt, use less
CPU and stutter less with it. Most distributions include the driver but don't turn
it on. If yours is off, the app asks once whether to turn it on, which needs your
password. You can also do it later from **Health → Speed up plugins**. Once it's
on, close your DAW and open it again so Wine starts using the driver.

### Programs that only use ASIO (Cubase)

Some Windows programs only talk to sound cards through ASIO. They still make
sound here: Cubase, for example, installs its own "Steinberg built-in ASIO
Driver", which plays through your normal Linux audio. If you record or play live
and need less delay or more channels, turn on **Health → Audio → WineASIO
driver** and pick WineASIO as the ASIO driver in the program. Its settings are
under **WineASIO settings** on the same page, and behind the driver's Control
Panel button in the program. It needs PipeWire (with the `pipewire-jack` package)
or JACK.

### Drag and drop

You can drag samples and loops from your Linux file manager onto a Windows plugin,
and drag sounds or MIDI out of a plugin (Kontakt, sample players, drum machines)
into your DAW or a folder. This works in DAWs running under X11 or XWayland, which
covers nearly all of them.

If files you drop onto a plugin never arrive, the DAW's own window is catching
them. **REAPER** is the one DAW known to do this. Click the gear button beside
the plugin on the Plugins tab and set **Fix dropping files onto the plugin** to
On. Then remove the plugin and add it again in your DAW.

### Keeping sample libraries on another drive

**For new installs**, set the library or content location in the vendor's own
app (Native Access, IK Product Manager, Steinberg Library Manager, the Spitfire
app) to a folder on the other drive. Windows programs see your whole Linux
system as drive `Z:`, so the folder `/mnt/samples` is `Z:\mnt\samples`.

**To move what's already installed**, move the folder and leave a link in its
place:

1. Close your DAW and the app, then stop the app's Windows programs:

   ```sh
   WINEPREFIX=~/.local/share/vstenv/prefix ~/.local/share/vstenv/wine/*/bin/wineserver -k
   ```

2. Move the folder and link it back. For example, for one library:

   ```sh
   mv "$HOME/.local/share/vstenv/prefix/drive_c/users/Public/Documents/Alicias Keys Library" /mnt/samples/
   ln -s "/mnt/samples/Alicias Keys Library" "$HOME/.local/share/vstenv/prefix/drive_c/users/Public/Documents/"
   ```

   Or for the whole Windows folder:

   ```sh
   mv ~/.local/share/vstenv/prefix /mnt/big/vstenv-prefix
   ln -s /mnt/big/vstenv-prefix ~/.local/share/vstenv/prefix
   ```

3. Open the app and check the **Health** tab.

Good to know:

- **Moving the whole Windows folder:** put it on a Linux-formatted drive (ext4,
  btrfs or xfs), not an exFAT or NTFS drive. Libraries on their own are fine on
  any drive.
- **Where the drive should be mounted:** somewhere like `/mnt`, `/media`,
  `/run/media` or your home folder. The app can't see system folders such as
  `/usr` or `/tmp`.
- **Before you start:** the drive has to be connected and mounted before you
  start the app or your DAW.
- **Removing the environment:** **Remove the environment…** deletes the link,
  not the moved folder.
- **Untested:** moving a library or the whole folder this way hasn't been
  tested yet, so please report how it goes.

## Linux versions and desktops

The app comes with everything it needs, so it runs on any Linux system with
Flatpak.

- **Tested:** Linux Mint 22.3 and Ubuntu 24.04 have been tested end to end, and
  Fedora 43 for setup. Users report it working on Fedora 44 and Ubuntu Studio
  24.04.
- **Desktops:** it's developed on Cinnamon, and users report it working on
  GNOME and niri. KDE Plasma should work too but hasn't been tested yet.
- **Your own Wine:** if you have Wine installed already, it's left alone.

## Questions

**Do I need Windows, or a Windows licence?** No.

**Do I need to install Wine?** No. The app brings its own copy and keeps it
separate from any Wine you already have.

**Will my plugin licences work?** Yes. Sign in with the vendor's app as you would
on Windows. iLok licensing works too (tested with Soundtoys).

**My plugin has a Linux version. Should I use that instead?** Yes. A native Linux
plugin doesn't need this app at all, and runs better.

**Why isn't it on Flathub?** The app has to share Windows programs with your DAW,
which needs a permission Flathub doesn't allow. It's distributed from this
project's own signed repository instead.

**Does it change my system?** It only writes inside your home folder.

## For the technically curious

- [How it works](docs/how-it-works.md): what each vendor's software needs under
  Wine and what the app does about it, plus the detailed test results.
- [The command line](docs/command-line.md): every feature as a command, and
  running from source.
- [Development](docs/development.md): building, tests, releases, reviewing
  recipes.
- [The Wine patches](patches/wine/README.md).

## How this build is made

Both builds ran on public GitHub Actions on the fork, from the commits on this branch:

- Run A, [v0.1.173-cubase.5](https://github.com/adamdelman/vstenv/actions/runs/46403289112),
  built the patched Wine DLLs (`wine-fixes-11.17.tar.gz`) and the yabridge build from the Wine
  sources plus `patches/wine/`.
- Run B, [v0.1.173-cubase.6](https://github.com/adamdelman/vstenv/actions/runs/46444312302),
  built the Flatpak you install. That Flatpak downloads run A's files by their sha256, given below.
  (The v0.1.173-cubase.6 release page also carries a rebuilt wine-fixes and yabridge archive from
  run B; the app does not use them.)

The permissions the Flatpak asks for, and everything the app downloads with the sha256 it must match, are listed below.

## What the Flatpak can access, and what it downloads

### Windows programs run with your full rights

The Flatpak is a way to install and update the app. It is not a sandbox
for the Windows programs. Two permissions together remove the sandbox:

- `--talk-name=org.freedesktop.Flatpak` lets the app start programs on your
  computer outside the Flatpak (`flatpak-spawn --host`, `vstenv/host.py`).
  Wine and the Windows programs it runs are started that way.
- `--filesystem=host` lets the app see and change every file you can.

So a Windows program started by this app can read and write everything your
user account can, and can start other programs as you. The same is true of
Wine from your distribution. Flathub's own rules treat these permissions as
"no sandbox at all".

Why both are needed: a DAW on your computer loads Windows plugins through
yabridge, and yabridge and this app must talk to one and the same
wineserver (Wine's background process for a prefix). A wineserver
identifies its clients by process id, and a Flatpak has its own process id
namespace, so Wine has to run in the host's.

### Every permission in `flatpak/io.github.dguedry.vstenv.yml`

| Permission | Why, and the code that needs it |
|---|---|
| `--share=network` | Vendor store apps and the downloads in the table below. |
| `--share=ipc`, `--socket=x11`, `--device=dri` | Wine draws through X11 (XWayland on Wayland) with OpenGL and Vulkan. |
| `--socket=pulseaudio` | Sound from standalone Windows programs. |
| `--allow=devel` | Wine needs ptrace for exception handling. |
| `--allow=multiarch` | 32-bit Windows installers: Wine's WoW64 needs the `modify_ldt` system call that Flatpak otherwise blocks. |
| `--talk-name=org.freedesktop.Flatpak` | Runs Wine on the host (`vstenv/host.py`), as explained above. |
| `--filesystem=host` | The shared wineserver opens files for every Windows program, so this app has to see every path a plugin can reach: Documents, Music, sample libraries wherever you keep them. |
| `--filesystem=/tmp` | The wineserver's socket is `/tmp/.wine-<uid>` on the host. Sandbox and host must use the same file to share one wineserver. |
| `--filesystem=~/.vst`, `~/.vst3`, `~/.clap`, `~/.local/share/yabridge`, `~/.local/bin`, `~/.config/yabridgectl` (all `:create`) | Where DAWs on the host look for bridged plugins, and where yabridge and `yabridgectl` keep their files. |
| `--env=WINEDLLOVERRIDES=winemenubuilder.exe=d;mscoree=d;mshtml=d` | An environment setting, not an access right. |

The manifest's comments give the same reasons in more detail. The Flathub
lint job in CI is advisory only (`lint-exceptions.json`).

### What it downloads

Wine is not in the Flatpak; the app downloads it on first start. A file
whose sha256 differs from the pin is refused (`vstenv/download.py`, `fetch`).

| What | Source and version | sha256 pin |
|---|---|---|
| Wine 11.17 staging (`vstenv/wine.py`, `WINE_BUILD`) | [Kron4ek/Wine-Builds, release 11.17](https://github.com/Kron4ek/Wine-Builds/releases/download/11.17/wine-11.17-staging-amd64-wow64.tar.xz). No lookup of a "latest" release. The copy attached to our release v0.1.173-cubase.2 has the identical sha256. | `278d80f3073f1a81386baafb41b83638d89eedaffb640f31599855145ed4fd7b` |
| Wine fixes: patched DLLs and WineASIO (`vstenv/winefixes.py`, `WINE_FIXES`) | [adamdelman/vstenv, release v0.1.173-cubase.5](https://github.com/adamdelman/vstenv/releases/download/v0.1.173-cubase.5/wine-fixes-11.17.tar.gz). Each file inside is also checked against the archive's `manifest.json`. | `14a004487368cf8e8b9cfa62a1be6709e90563a114121b90ce91adf841b93558` |
| yabridge (`vstenv/yabridge.py`, `YABRIDGE`) | [adamdelman/vstenv, release v0.1.173-cubase.5](https://github.com/adamdelman/vstenv/releases/download/v0.1.173-cubase.5/yabridge-7529c2d-wine-11.17.tar.gz), built by CI against the Wine above. No lookup of a "latest" release and no fallback to another source. | `ee3b11bb1be2ecada7bb2f16c6df0f1d5321c59d7bd29bdfd5fea25e0a6aa3a7` |
| Wine Mono 11.3.0 (`vstenv/mono.py`) | [dl.winehq.org](https://dl.winehq.org/wine/wine-mono/11.3.0/wine-mono-11.3.0-x86.msi). The version is the one this Wine asks for; a version without a pin is refused. | `df2dfc1665c2511882e7cabd56eafd0c0a3d94e5a7e86f969277f6c189d418d3` |
| DXVK 3.1 (`vstenv/dxvk.py`) | [doitsujin/dxvk, v3.1](https://github.com/doitsujin/dxvk/releases/download/v3.1/dxvk-3.1.tar.gz) | `30f9cc326874be344285582275446968cfa4c069db31ce56df312d6644179154` |
| VC++ 2019 redistributable, for `ucrtbase.dll` (`vstenv/runtime.py`) | Microsoft, `download.visualstudio.microsoft.com` | `52b196bbe9016488c735e7b41805b651261ffa5d7aa86eb6a1d0095be83687b2` |
| 7-Zip 26.03 (`vstenv/tools.py`), only if the computer has no new enough 7-Zip | [ip7z/7zip, 26.03](https://github.com/ip7z/7zip/releases/download/26.03/7z2603-linux-x64.tar.xz) | `dc99eff5008f1ab79bd7084c68513701547a808a89502bf4133683535ab3c695` |
| Selawik font (`vstenv/fontalias.py`) | [microsoft/Selawik, 1.01](https://github.com/microsoft/Selawik/releases/download/1.01/Selawik_Release.zip) | `3f62c51e05e3b5a1e6241cf92a371f0be2ea1183aa87b30718bbd40832a8d423` |
| WebView2 runtime (`vstenv/webview2.py`), only for programs that need it | Microsoft's installer on `msedge.sf.dl.delivery.mp.microsoft.com` | `91d82975e73cf4c0b1315679282c9f67e6cdbfeefc0ac6eaf2e68e5be71e982e` |
| VC++ 2022 redistributable (`vstenv/runtime.py`, `VC2022_URL`) | Microsoft, `aka.ms/vs/17/release/vc_redist.x64.exe` (always the current one) | **not pinned** |
| DejaVu and Liberation fonts (`vstenv/runtime.py`, `FONT_FALLBACK`), only if the computer lacks them | GitHub releases of the font projects (DejaVu 2.37, Liberation 2.1.5) | **not pinned** |
| `recipes.json` (`vstenv/recipes.py`, `TABLE_URL`) | `raw.githubusercontent.com/dguedry/vstenv/main`, fetched at setup and by `vstenv recipe update` | **not pinned** (follows `main`) |

`recipes.json` can only choose from fixed menus: for a program or plugin
which Direct3D it gets (DXVK, Wine's own, none), a few on/off switches
(keep the window manager away, software rendering for an embedded browser,
Wine's menu colours, hide Wine from a plugin, drop-target workaround), and
for an installer file one of the fixed ways to run it (unattended,
Windows version, Direct3D, disable one DLL from a fixed list, run as a
program). It cannot hold commands, paths or URLs. If it cannot be fetched,
the copy shipped with the app is used.

Two of the settings change how the patched Wine server (`bin/wineserver` in the
Wine fixes download) schedules a program's threads. Both are per program and
**off by default**; nothing turns them on by program name:

- `audio_helpers=on`: the program's threads at Windows priority 15 and up run
  `SCHED_FIFO` (70 to 80), where the user's `RLIMIT_RTPRIO` allows it. The app
  starts the program with `WINE_RT_THREADS=1`.
- `reset_inherited_rt=on`: a new thread that starts `SCHED_FIFO` or `SCHED_RR`
  because its creator was (yabridge's setup threads) goes back to normal. The
  app starts the program with `WINE_RESET_INHERITED_RT=1`.

The user, or a shared recipe the user chooses to apply, turns them on
(`vstenv recipe set program NAME audio_helpers=on`). Without them the server
leaves thread scheduling as stock Wine does.

Steinberg's own files are not downloaded by this app. Steinberg's Download
Assistant, running in the Wine prefix, downloads them from Steinberg.

### What the app changes in Steinberg's Download Assistant

- One edit to a Steinberg file: it adds the line `-Dprism.lcdtext=false` to
  `[JVMOptions]` in the Download Assistant's own launcher file,
  `app/Steinberg Download Assistant.cfg`. Without it JavaFX draws jagged
  text under Wine. The Download Assistant replaces that file when it updates
  itself, so the line is added again before every launch
  (`vstenv/vendors/steinberg/__init__.py`, `fix_cfg`).
- In Wine's registry, for the Download Assistant's exe only: the DLL
  overrides `d3d9`, `d3d10core`, `d3d11` and `dxgi` set to `builtin`.
- It installs Wine Mono into the prefix, because Steinberg's Install
  Assistant is a .NET program.
- No other Download Assistant setting is written.

### The MSI fallback for packages the Install Assistant refused

The Install Assistant checks the signature of a package's `preinstall.ps1`
with Windows' WinVerifyTrust. Wine cannot verify PowerShell signatures, so
every package with such a script fails with `preinstall.ps1: not trusted`
(error 231). `vstenv/installers/steinberg.py` finishes those packages:

- It runs only for packages the Install Assistant already failed: it finds
  `Steinberg_<name>_Installer.json` files with `"success": false` in the
  prefix's Temp folder. Packages that installed normally are not touched.
- It runs after the Download Assistant exits, or when you run
  `vstenv finish-installs` or press "Finish interrupted installs" in the
  window. It can also install a Steinberg package zip you hand to the app.
- It unpacks the package, reads `setup.xml` and runs Steinberg's own MSI
  files with `msiexec /i <msi> /qn`. It does not run `preinstall.ps1`. The
  code's comment says the scripts seen so far only stop running Steinberg
  processes; the app does not check that for each package.
- It skips an MSI when the same or a newer version is installed, and it
  never edits an MSI or a Steinberg file already installed. The one file it
  writes is the package's status JSON, set to `"success": true` after all
  its MSIs installed.

### Licensing

This repository contains no Steinberg program or file, and nothing that
checks, replaces or bypasses a Steinberg license. Steinberg's software is
downloaded and installed by Steinberg's own programs, with the one launcher
setting and the status file described above. You activate through
Steinberg's own programs (Activation Manager, Licensing) with your own
license. The patched `advapi32.dll` in the Wine fixes is a change to
Wine: it keeps credential attributes, which Steinberg's License Engine uses
to keep your sign-in.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE). The patches under
[`patches/wine/`](patches/wine/) modify Wine and are covered by Wine's own licence
(LGPL-2.1-or-later), as are the files built from them; see
[`patches/wine/README.md`](patches/wine/README.md).
