"""Exercise the local installer without network access or global tool writes."""
import os
import re
from pathlib import Path
import shutil
import subprocess
import zipfile

from ldraw_tools.common import ROOT


def executable(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('#!/bin/sh\nset -eu\n' + body)
    path.chmod(0o755)


def test_local_tool_install_and_library_rerun(tmp_path):
    project = tmp_path / 'project with spaces'
    (project / 'scripts').mkdir(parents=True)
    shutil.copy(ROOT / 'scripts/setup-tools.sh', project / 'scripts/setup-tools.sh')
    executable(project / 'bin/uv', '''
if [ "$1" = --version ]; then echo 'uv 0.9.3'; exit 0; fi
printf '%s|%s|%s|%s|%s\n' "$UV_TOOL_DIR" "$UV_TOOL_BIN_DIR" "$UV_CACHE_DIR" "$UV_PYTHON_INSTALL_DIR" "$*" >> "$INSTALL_LOG"
''')
    archive = tmp_path / 'complete.zip'
    with zipfile.ZipFile(archive, 'w') as z:
        z.writestr('ldraw/LDConfig.ldr', '0 fixture\n')
        z.writestr('ldraw/parts/3001.dat', '0 brick\n')
        z.writestr('ldraw/p/stud.dat', '0 stud\n')
    bun_zip = tmp_path / 'bun.zip'
    with zipfile.ZipFile(bun_zip, 'w') as z:
        z.writestr('bun-test/bun', '#!/bin/sh\necho 1.4.4\n')
    mpd2glb_zip = tmp_path / 'mpd2glb.zip'
    with zipfile.ZipFile(mpd2glb_zip, 'w') as z:
        z.writestr('mpd2glb-0.9.1/mpd2glb.mjs', '// bundle\n')
        z.writestr('mpd2glb-0.9.1/README.md', 'not installed\n')
    commands = tmp_path / 'commands'
    executable(commands / 'curl', '''
url=$*
while [ "$1" != --output ]; do shift; done
case "$url" in
  */oven-sh/bun/*) cp "$TEST_BUN" "$2"; printf 'bun\n' >> "$DOWNLOAD_LOG" ;;
  */anteloc/mpd2glb/*) cp "$TEST_MPD2GLB" "$2"; printf 'mpd2glb\n' >> "$DOWNLOAD_LOG" ;;
  *) cp "$TEST_ARCHIVE" "$2"; printf 'download\n' >> "$DOWNLOAD_LOG" ;;
esac
''')
    env = dict(os.environ, PATH=str(commands) + os.pathsep + os.environ['PATH'],
               TEST_ARCHIVE=str(archive), TEST_BUN=str(bun_zip), TEST_MPD2GLB=str(mpd2glb_zip), INSTALL_LOG=str(tmp_path / 'install.log'),
               DOWNLOAD_LOG=str(tmp_path / 'download.log'))
    command = ['sh', str(project / 'scripts/setup-tools.sh')]
    subprocess.run(command, cwd=tmp_path, env=env, check=True, capture_output=True)
    assert (project / 'data/ldraw/parts/3001.dat').exists()
    installs = (tmp_path / 'install.log').read_text().splitlines()
    assert len(installs) == 6
    for row in installs:
        assert row.startswith('|'.join(str(project / p) for p in
                              ['bin/uv-tools', 'bin', '.cache/uv', 'bin/python']) + '|')
        assert 'tool install --python 3.13 --reinstall ' in row and 'https://github.com/anteloc/' in row
    assert 'ldraw_xray-0.5.0' in installs[0]
    assert 'jev_rerank-0.5.0' in installs[1]
    assert 'ldraw_annotator_nova-0.5.0' in installs[2]
    assert 'lsynth_nova-0.5.0' in installs[3]
    assert 'ldraw_mujoco-0.5.0' in installs[4]
    assert re.search(r'x2cad\[preview,bricks\] @ https://\S+/x2cad/archive/[0-9a-f]{40}\.tar\.gz$', installs[5])
    subprocess.run(command, cwd=tmp_path, env=env, check=True, capture_output=True)
    assert len((tmp_path / 'install.log').read_text().splitlines()) == 12
    # Pinned bun and mpd2glb land in bin/ and are not downloaded again while they match.
    assert os.access(project / 'bin/bun', os.X_OK)
    assert (project / 'bin/mpd2glb.mjs').read_text() == '// bundle\n'
    assert not (project / 'bin/README.md').exists()
    assert (project / 'bin/.mpd2glb-version').read_text() == '0.9.1\n'
    assert (tmp_path / 'download.log').read_text().splitlines() == ['bun', 'mpd2glb', 'download']
    assert not list((project / '.cache').glob('setup.*'))
    (project / 'data/ldraw/LDConfig.ldr').unlink()
    result = subprocess.run(command, cwd=tmp_path, env=env, capture_output=True, text=True)
    assert result.returncode == 2
    assert 'incomplete' in result.stderr
    assert (project / 'data/ldraw/parts/3001.dat').exists()


def test_viewer_install_reuses_pin_and_preserves_install_on_failure(tmp_path):
    import tarfile
    project = tmp_path / 'project with spaces'
    (project / 'scripts').mkdir(parents=True)
    shutil.copy(ROOT / 'scripts/setup-viewer.sh', project / 'scripts/setup-viewer.sh')
    source = tmp_path / 'archive/library'
    for name in ['public/assets/ldbi/js/three.min.js', 'public/assets/ldbi/js/LDRLoader.js',
                 'public/assets/js/ldraworgscene.js', 'public/assets/js/WebGL.js', 'LICENSE']:
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('fixture')
    archive = tmp_path / 'viewer.tar.gz'
    with tarfile.open(archive, 'w:gz') as tar:
        tar.add(source, arcname='library')
    commands = tmp_path / 'commands'
    executable(commands / 'curl', '''
while [ "$1" != --output ]; do shift; done
cp "$TEST_ARCHIVE" "$2"
printf 'download\n' >> "$DOWNLOAD_LOG"
''')
    env = dict(os.environ, PATH=str(commands) + os.pathsep + os.environ['PATH'],
               TEST_ARCHIVE=str(archive), DOWNLOAD_LOG=str(tmp_path / 'downloads'))
    cmd = ['sh', str(project / 'scripts/setup-viewer.sh')]
    for _ in range(2):
        subprocess.run(cmd, env=env, capture_output=True, check=True)
    vendor = project / 'bin/ldbi-viewer'
    assert (tmp_path / 'downloads').read_text().splitlines() == ['download']
    assert (vendor / 'LICENSE-ldraworg-library.txt').read_text() == 'fixture'
    (vendor / '.revision').write_text('old revision')
    archive.write_text('broken download')
    failed = subprocess.run(cmd, env=env, capture_output=True)
    assert failed.returncode != 0
    assert (vendor / 'js/ldraworgscene.js').read_text() == 'fixture'
    assert not list((project / '.cache').glob('viewer-setup.*'))


# --- platform setup scripts: dispatcher, questions, prerequisites -----------------------------

PLATFORM_FILES = ['setup.sh', 'scripts/setup-macos.sh', 'scripts/setup-linux.sh', 'scripts/setup-win-wsl.sh',
                  'scripts/setup-lib.sh', 'scripts/setup-tools.sh']
SYSTEM_TOOLS = ['sh', 'sed', 'grep', 'cat', 'dirname', 'tr', 'mkdir', 'rm', 'ls', 'touch', 'chmod']


def platform_project(tmp_path, *, uname='Darwin', machine='arm64', osrelease=None, tools=('curl', 'tar', 'unzip')):
    """A copy of the setup scripts with a stub installer and a PATH holding only what a test allows."""
    project = tmp_path / 'project with spaces'
    for name in PLATFORM_FILES:
        (project / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / name, project / name)
        (project / name).chmod(0o755)
    executable(project / 'scripts/setup-core.sh', 'echo "CORE RAN"\ntouch "$(dirname "$0")/../core.ran"\n')
    commands = tmp_path / 'commands'
    for name in SYSTEM_TOOLS:
        real = shutil.which(name)
        (commands).mkdir(parents=True, exist_ok=True)
        if not (commands / name).exists():
            (commands / name).symlink_to(real)
    executable(commands / 'uname', f'if [ "$1" = -m ]; then echo {machine}; else echo {uname}; fi\n')
    for tool in tools:
        executable(commands / tool, 'exit 0\n')
    if osrelease is not None:
        (tmp_path / 'osrelease').write_text(osrelease + '\n')
    env = {'PATH': str(commands), 'HOME': str(tmp_path), 'LDRAW_SETUP_OSRELEASE': str(tmp_path / 'osrelease'),
           'LDRAW_SETUP_APPLICATIONS': str(tmp_path / 'Applications')}
    return project, commands, env


def run_setup(project, env, script, *args, **extra):
    return subprocess.run(['/bin/sh', str(project / script), *args], env=dict(env, **extra), stdin=subprocess.DEVNULL,
                          capture_output=True, text=True)


def test_setup_sh_picks_the_script_for_the_platform(tmp_path):
    for uname, osrelease, expected in [('Darwin', None, 'macos'), ('Linux', '6.1.0-generic', 'linux'),
                                       ('Linux', '5.15.167.4-microsoft-standard-WSL2', 'win-wsl'),
                                       ('Linux', '4.4.0-19041-Microsoft', 'win-wsl')]:
        project, _, env = platform_project(tmp_path / expected, uname=uname, osrelease=osrelease)
        for name in ['setup-macos.sh', 'setup-linux.sh', 'setup-win-wsl.sh']:
            executable(project / 'scripts' / name, f'echo "ran {name} $*"\n')
        result = run_setup(project, env, 'setup.sh', '--check')
        assert result.stdout.strip() == f'ran setup-{expected}.sh --check', (uname, osrelease, result)
    project, _, env = platform_project(tmp_path / 'other', uname='FreeBSD')
    result = run_setup(project, env, 'setup.sh')
    assert result.returncode == 2 and 'unsupported system FreeBSD' in result.stderr


def test_macos_setup_asks_before_installing_and_never_installs_leocad(tmp_path):
    project, commands, env = platform_project(tmp_path)
    # No LeoCAD and nobody to ask: it stops and says how to install it, without touching anything.
    result = run_setup(project, env, 'scripts/setup-macos.sh')
    assert result.returncode == 2 and 'LeoCAD: not found' in result.stdout and 'no terminal to ask' in result.stderr
    assert 'leocad.org' in result.stdout and not (project / 'core.ran').exists()
    # --check reports the same and changes nothing.
    result = run_setup(project, env, 'scripts/setup-macos.sh', '--check')
    assert result.returncode == 0 and 'nothing was changed' in result.stdout and not (project / 'core.ran').exists()
    assert 'uv 0.9.3' in result.stdout and 'ldraw-mujoco 0.5.0' in result.stdout and 'mpd2glb 0.9.1' in result.stdout
    # --yes accepts the questions: continues without LeoCAD and runs the installer once.
    result = run_setup(project, env, 'scripts/setup-macos.sh', '--yes')
    assert result.returncode == 0 and 'CORE RAN' in result.stdout and (project / 'core.ran').exists()
    assert not (project / 'bin').exists(), 'the setup scripts never put LeoCAD (or anything) in bin/ themselves'


def test_leocad_found_through_leocad_variable_path_or_applications(tmp_path):
    project, commands, env = platform_project(tmp_path)
    mine = tmp_path / 'my apps/LeoCAD'
    executable(mine, 'exit 0\n')
    result = run_setup(project, env, 'scripts/setup-macos.sh', '--check', LEOCAD=str(mine))
    assert f'LeoCAD: {mine} (your own installation)' in result.stdout
    app = tmp_path / 'Applications/LeoCAD.app/Contents/MacOS/LeoCAD'
    executable(app, 'exit 0\n')
    result = run_setup(project, env, 'scripts/setup-macos.sh', '--check')
    assert f'LeoCAD: {app} (your own installation)' in result.stdout
    app.unlink()
    executable(commands / 'leocad', 'exit 0\n')
    result = run_setup(project, env, 'scripts/setup-macos.sh', '--check')
    assert f'LeoCAD: {commands / "leocad"} (your own installation)' in result.stdout


def run_with_terminal(project, env, script, answers, *args):
    """Run a setup script with a pseudo-terminal as stdin and type the answers into it."""
    import pty
    master, slave = pty.openpty()
    process = subprocess.Popen(['/bin/sh', str(project / script), *args], env=env, stdin=slave,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    os.close(slave)
    os.write(master, answers.encode())
    out, err = process.communicate(timeout=30)
    os.close(master)
    return process.returncode, out, err


def test_questions_are_asked_on_a_terminal_and_declining_cancels(tmp_path):
    project, commands, env = platform_project(tmp_path)
    # No LeoCAD: the first question is whether to continue without it.
    status, out, _ = run_with_terminal(project, env, 'scripts/setup-macos.sh', 'n\n')
    assert status == 1 and 'Continue without LeoCAD?' in out and 'Cancelled' in out and not (project / 'core.ran').exists()
    # LeoCAD present: the only question is the approval; the default answer (Enter) is no.
    executable(commands / 'leocad', 'exit 0\n')
    status, out, _ = run_with_terminal(project, env, 'scripts/setup-macos.sh', '\n')
    assert status == 1 and 'Install the tools listed above' in out and 'Continue without LeoCAD' not in out
    assert not (project / 'core.ran').exists()
    status, out, _ = run_with_terminal(project, env, 'scripts/setup-macos.sh', 'y\n')
    assert status == 0 and 'CORE RAN' in out and (project / 'core.ran').exists()
    assert 'Setup finished' in out and '~/.zshrc' in out


def test_linux_setup_checks_tools_and_offers_to_install_them(tmp_path):
    project, commands, env = platform_project(tmp_path, uname='Linux', machine='x86_64', osrelease='6.1.0-generic', tools=('curl', 'tar'))
    result = run_setup(project, env, 'scripts/setup-linux.sh', '--yes')
    assert result.returncode == 2 and 'missing: unzip' in result.stderr and not (project / 'core.ran').exists()
    # Debian/Ubuntu: with sudo and apt-get present, --yes installs what is missing, then continues.
    log = tmp_path / 'apt.log'
    executable(commands / 'sudo', f'if [ "$1" = -n ]; then exit 0; fi\nprintf "%s\\n" "$*" >> "{log}"\nif [ "$2" = install ]; then touch "{commands}/unzip"; chmod +x "{commands}/unzip"; fi\n')
    executable(commands / 'apt-get', 'exit 0\n')
    result = run_setup(project, env, 'scripts/setup-linux.sh', '--yes')
    assert result.returncode == 0, result.stderr
    assert 'apt-get install -y ca-certificates unzip' in log.read_text() and 'CORE RAN' in result.stdout
    # --check never installs system packages.
    (commands / 'unzip').unlink()
    log.unlink()
    result = run_setup(project, env, 'scripts/setup-linux.sh', '--check')
    assert result.returncode == 2 and not log.exists()


def test_linux_setup_warns_without_a_display_and_rejects_unknown_processors(tmp_path):
    project, commands, env = platform_project(tmp_path, uname='Linux', machine='x86_64', osrelease='6.1.0-generic')
    result = run_setup(project, env, 'scripts/setup-linux.sh', '--check')
    assert 'no display found' in result.stderr and 'Xvfb' in result.stderr
    result = run_setup(project, dict(env, DISPLAY=':0'), 'scripts/setup-linux.sh', '--check')
    assert 'no display' not in result.stderr
    project, commands, env = platform_project(tmp_path / 'odd', uname='Linux', machine='riscv64', osrelease='6.1.0-generic')
    assert 'unsupported processor riscv64' in run_setup(project, env, 'scripts/setup-linux.sh', '--check').stderr


def test_wsl_setup_requires_wsl2_and_the_linux_file_system(tmp_path):
    project, commands, env = platform_project(tmp_path / 'wsl1', uname='Linux', machine='x86_64', osrelease='4.4.0-19041-Microsoft')
    result = run_setup(project, env, 'scripts/setup-win-wsl.sh', '--check')
    assert result.returncode == 2 and 'run this inside WSL2' in result.stderr and 'wsl --install' in result.stderr
    project, commands, env = platform_project(tmp_path / 'wsl2', uname='Linux', machine='x86_64',
                                              osrelease='5.15.167.4-microsoft-standard-WSL2')
    executable(commands / 'leocad', 'exit 0\n')
    result = run_setup(project, env, 'scripts/setup-win-wsl.sh', '--check')
    assert result.returncode == 0, result.stderr
    assert 'Windows (WSL2)' in result.stdout and 'no WSLg display' in result.stderr
    assert 'nothing was changed' in result.stdout
    # Without LeoCAD the advice is specific to WSL2: the Linux build inside the distribution, system-wide.
    (commands / 'leocad').unlink()
    result = run_setup(project, env, 'scripts/setup-win-wsl.sh', '--check')
    assert 'Linux version of LeoCAD inside this WSL2 distribution' in result.stdout and 'setup-win-wsl' not in result.stderr
    # The script refuses to run from a Windows drive.
    text = (ROOT / 'scripts/setup-win-wsl.sh').read_text()
    assert "case \"$root\" in\n  /mnt/*)" in text and 'run ~/ldraw-nova/setup.sh' in text


def test_only_setup_sh_is_at_the_top_and_messages_point_to_it(tmp_path):
    assert not any((ROOT / name).exists() for name in ['setup-macos.sh', 'setup-linux.sh', 'setup-win-wsl.sh'])
    project, commands, env = platform_project(tmp_path)
    result = run_setup(project, env, 'setup.sh', '--help')
    assert result.returncode == 0 and result.stdout.startswith('Usage: ./setup.sh [--yes] [--check]')
    result = run_setup(project, env, 'setup.sh')   # no LeoCAD, no terminal
    assert 'Install LeoCAD and re-run' not in result.stdout  # stops at the question, before any re-run advice
    status, out, _ = run_with_terminal(project, env, 'setup.sh', 'n\n')
    assert status == 1 and 'Install LeoCAD and re-run ./setup.sh.' in out


def installed(project, commands, log, *, exit_code=0, report='{"checks_passed": true}'):
    """Pretend the tools and library are installed, LeoCAD is on PATH, and stub nova's renderer."""
    (project / 'data/ldraw/parts').mkdir(parents=True)
    executable(project / '.venv/bin/python', 'exit 0\n')
    executable(commands / 'leocad', 'exit 0\n')
    executable(project / 'ldraw-agent', f'printf "%s|%s\\n" "$LEOCAD" "$*" >> "{log}"\ncat "$4" >> "{log}"\n'
                                         f"printf '%s\\n' '{report}'\nexit {exit_code}\n")


def test_check_renders_one_brick_with_the_leocad_it_found(tmp_path):
    project, commands, env = platform_project(tmp_path)
    log = tmp_path / 'render.log'
    installed(project, commands, log)
    result = run_setup(project, env, 'setup.sh', '--check')
    assert result.returncode == 0 and 'LeoCAD test render (one brick, as review renders): ok' in result.stdout
    model = project / '.cache/setup-render-check/setup-render-check.ldr'
    call, *content = log.read_text().splitlines()
    assert call == f'{commands / "leocad"}|--library {project / "data/ldraw"} cad-check {model} --timeout 120'
    assert content[-1].strip() == '1 4 0 0 0 1 0 0 0 1 0 0 0 1 3001.dat' and not model.parent.exists()


def test_render_check_is_skipped_before_install_and_without_leocad(tmp_path):
    project, commands, env = platform_project(tmp_path)
    log = tmp_path / 'render.log'
    executable(commands / 'leocad', 'exit 0\n')
    executable(project / 'ldraw-agent', f'echo called >> "{log}"\n')
    result = run_setup(project, env, 'setup.sh', '--check')
    assert result.returncode == 0 and 'test render: skipped until setup has installed' in result.stdout and not log.exists()
    (commands / 'leocad').unlink()
    (project / 'data/ldraw/parts').mkdir(parents=True)
    executable(project / '.venv/bin/python', 'exit 0\n')
    result = run_setup(project, env, 'setup.sh', '--check')
    assert 'LeoCAD: not found' in result.stdout and 'test render' not in result.stdout and not log.exists()


def test_failed_render_is_reported_with_platform_hints_and_a_failing_status(tmp_path):
    failure = '{"checks_passed": false, "error": "LeoCAD render failed: could not connect to display"}'
    project, commands, env = platform_project(tmp_path / 'linux', uname='Linux', machine='x86_64', osrelease='6.1.0-generic')
    installed(project, commands, tmp_path / 'linux.log', exit_code=2, report=failure)
    result = run_setup(project, env, 'setup.sh', '--check')
    assert result.returncode == 1 and 'FAILED' in result.stdout and 'could not connect to display' in result.stdout
    assert 'LIBGL_ALWAYS_SOFTWARE=1' in result.stdout and 'X display' in result.stdout
    # After installing, the tools stay installed but the run fails, and says how to re-test.
    result = run_setup(project, env, 'setup.sh', '--yes')
    assert result.returncode == 1 and 'CORE RAN' in result.stdout
    assert 'The tools are installed, but LeoCAD could not render' in result.stdout and './setup.sh --check' in result.stdout
    # A zero exit without a passing report is not a pass either.
    project, commands, env = platform_project(tmp_path / 'wsl', uname='Linux', machine='x86_64',
                                              osrelease='5.15.167.4-microsoft-standard-WSL2')
    installed(project, commands, tmp_path / 'wsl.log', exit_code=0, report='{"checks_passed": false}')
    result = run_setup(project, env, 'setup.sh', '--check')
    assert result.returncode == 1 and 'renders through WSLg' in result.stdout and 'wsl --update' in result.stdout


def test_successful_install_ends_with_a_passing_render(tmp_path):
    project, commands, env = platform_project(tmp_path)
    installed(project, commands, tmp_path / 'render.log')
    result = run_setup(project, env, 'setup.sh', '--yes')
    assert result.returncode == 0 and 'CORE RAN' in result.stdout
    assert result.stdout.index('CORE RAN') < result.stdout.index('test render') < result.stdout.index('Setup finished')
