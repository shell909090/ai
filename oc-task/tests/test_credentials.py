import os
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch


client = runpy.run_path(str(Path(__file__).resolve().parents[1] / "oc-task"))


class CredentialsTest(unittest.TestCase):
    def test_default_order_and_suffix_selection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = root / "xdg"
            files = config / "opencode"
            files.mkdir(parents=True)
            for name in ("web.env.age", "web.env.gpg", "web.env", "custom.txt"):
                (files / name).write_text("OPENCODE_SERVER_PASSWORD=plain\n")
            for name in ("age", "gpg"):
                program = root / name
                checks = ('case " $* " in *" $HOME/.config/age/agent.key "*) ;; *) exit 1 ;; esac\n'
                          if name == "age" else "")
                program.write_text("#!/bin/sh\n" + checks + f"echo OPENCODE_SERVER_PASSWORD={name}\n")
                program.chmod(0o700)
            env = {"HOME": directory, "XDG_CONFIG_HOME": str(config),
                   "PATH": os.pathsep.join((directory, os.defpath))}
            with patch.dict(os.environ, env, clear=True):
                credentials = client["credentials"]
                self.assertEqual(credentials(files / "custom.txt"), ("opencode", "plain"))
                for filename, expected in (("web.env.age", "age"), ("web.env.gpg", "gpg"), ("web.env", "plain")):
                    self.assertEqual(credentials(), ("opencode", expected))
                    (files / filename).unlink()
