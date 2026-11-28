import sys

from support import Suite


NORMAL_UTILITIES = (
    "b2sum", "base32", "base64", "basename", "basenc", "cat",
    "chcon", "chgrp", "chmod", "chown", "chroot", "cksum", "comm",
    "cp", "csplit", "cut", "date", "dd", "df", "dir", "dircolors",
    "dirname", "du", "echo", "env", "expand", "expr", "factor",
    "false", "fmt", "fold", "groups", "head", "hostid", "id",
    "install", "join", "link", "ln", "logname", "ls", "md5sum",
    "mkdir", "mkfifo", "mknod", "mktemp", "mv", "nice", "nl",
    "nohup", "nproc", "numfmt", "od", "paste", "pathchk", "pinky",
    "pr", "printenv", "printf", "ptx", "pwd", "readlink", "realpath",
    "rm", "rmdir", "runcon", "seq", "sha1sum", "sha224sum",
    "sha256sum", "sha384sum", "sha512sum", "shred", "shuf", "sleep",
    "sort", "split", "stat", "stdbuf", "stty", "sum", "sync", "tac",
    "tail", "tee", "test", "timeout", "touch", "tr", "true",
    "truncate", "tsort", "tty", "uname", "unexpand", "uniq", "unlink",
    "users", "vdir", "wc", "who", "whoami", "yes",
)


def run(s: Suite) -> None:
    if sys.platform != "linux":
        print("[SKIP] exhaustive help parity uses the Linux v9.12 reference")
        return

    assert len(NORMAL_UTILITIES) == 103
    assert len(set(NORMAL_UTILITIES)) == len(NORMAL_UTILITIES)

    for utility in NORMAL_UTILITIES:
        s.case(utility, ["--help"])
    s.case("[", ["--help", "]"])

    for utility in NORMAL_UTILITIES:
        s.symlink_dispatch(utility, ["--help"])
        (s.root / utility).unlink()
    s.symlink_dispatch("[", ["--help", "]"])
    (s.root / "[").unlink()
