"""L1-01: the stack profile (docs/any-legacy.md, section 4): languages, family, what the codebase has and the prompts'
words, worked out with no model after the snapshot; `--legacy` overrides the family; status and the reports show it."""
import contextlib
import io
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from reframe.core import cli, commands
from reframe.core.runfolder import RunFolder
from reframe.report import build
from reframe.source import profile, snapshot
from tests import stacks


class ProfileTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def of(self, name, told=None):
        return profile.profile_folder(stacks.write(Path(self.tmp.name) / name, stacks.FIXTURES[name]), told)

    def test_the_family_of_each_fixture(self):
        self.assertEqual({name: self.of(name)["family"] for name in stacks.FIXTURES},
                         {"java": "java", "dotnet": "dotnet", "web-script": "web-script", "batch": "java", "mainframe": "mainframe", "mixed": "mixed"})

    def test_what_each_has_with_the_files_that_show_it(self):
        java = self.of("java")["has"]
        self.assertEqual(java["ui"]["files"], ["src/main/webapp/WEB-INF/jsp/orders/list.jsp", "src/main/webapp/WEB-INF/jsp/orders/new.jsp"])
        self.assertEqual(java["routes"]["files"], ["src/main/java/org/demo/shop/web/OrderController.java"])
        self.assertEqual(java["jobs"]["files"], ["src/main/java/org/demo/shop/jobs/NightlyReport.java"])
        self.assertEqual(java["data"]["files"], ["src/main/java/org/demo/shop/model/Order.java", "src/main/resources/schema.sql"])
        dotnet = self.of("dotnet")["has"]
        self.assertEqual(dotnet["routes"]["files"], ["Shop/App_Start/RouteConfig.cs", "Shop/Controllers/OrdersController.cs"])
        self.assertEqual(dotnet["data"]["files"], ["Shop/Data/ShopContext.cs", "Shop/Models/Order.cs"])
        batch = self.of("batch")["has"]
        self.assertEqual((batch["ui"]["count"], batch["routes"]["count"]), (0, 0))  # a batch system: no screens, no routes
        self.assertEqual(batch["jobs"]["files"], ["deploy/crontab", "src/main/java/org/demo/billing/BillingJobConfig.java"])
        mainframe = self.of("mainframe")["has"]
        self.assertEqual(mainframe["ui"]["files"], ["app/bms/MENU00.bms", "app/bms/SIGN00.bms"])
        self.assertEqual(mainframe["routes"]["files"], ["app/csd/DEMO.csd"])

    def test_libraries_in_the_tree_are_not_counted(self):
        java = self.of("java")
        self.assertEqual(java["skipped"], 1)  # jquery.min.js, in vendor/
        self.assertNotIn("JavaScript", java["languages"])
        self.assertEqual(java["languages"]["Java"]["files"], 4)

    def test_a_web_applications_libraries_and_build_wrappers(self):
        """Found on eShopModernizing (L1-09): unminified jQuery, Bootstrap and the like in Scripts/, ASP.NET's WebForms scripts and
        Popper's umd/ build outweighed the C#, so the profile said front-end; and mvnw.cmd and build.cmd were taken for jobs."""
        library = "!function(){" + "var a=1;\n" * 3000 + "}();\n"
        files = {**stacks.DOTNET, "Shop/Scripts/jquery-3.3.1.js": library, "Shop/Scripts/bootstrap.bundle.js": library,
                 "Shop/Scripts/modernizr-2.8.3.js": library, "Shop/Scripts/jquery.validate-vsdoc.js": library,
                 "Shop/Scripts/WebForms/WebForms.js": library, "Shop/Scripts/umd/popper.js": library, "Shop/Scripts/index.d.ts": library,
                 "Shop/Scripts/app.js": "function start() {\n  return 1;\n}\n", "build.cmd": "msbuild Shop.sln\n", "mvnw.cmd": "@echo off\n",
                 "jobs/nightly.bat": "Shop.exe --report\n"}
        found = profile.profile_folder(stacks.write(Path(self.tmp.name) / "eshop", files))
        self.assertEqual(found["family"], "dotnet")
        self.assertEqual(found["skipped"], 8)  # the seven libraries and the Shop's own minified jQuery
        self.assertEqual(found["languages"]["JavaScript"], {"files": 1, "lines": 3, "family": "front-end"})  # the application's own script stays
        self.assertEqual(found["has"]["jobs"]["files"], ["jobs/nightly.bat"])  # a batch file that runs the system is still a job

    def test_words_for_the_prompts(self):
        self.assertEqual(self.of("mainframe")["words"], {"languages": "COBOL", "follow": "a PERFORM, CALL or copybook", "program": "program"})
        self.assertEqual(self.of("java")["words"]["languages"], "Java and JSP")
        self.assertEqual(self.of("dotnet")["words"], {"languages": "C# and Razor", "follow": "a call, an include, an import or an inherited method",
                                                      "program": "source file"})

    def test_shared_extensions_by_content(self):
        self.assertEqual(profile.language("includes/db.inc", b"<?php\nfunction f() {}\n"), "PHP")
        self.assertEqual(profile.language("jcl/STEPS.inc", b"//STEP1 EXEC PGM=IEFBR14\n"), "JCL")
        self.assertEqual(profile.language("lib/util.inc", b"#include <stdio.h>\n"), "C")
        self.assertIsNone(profile.language("notes.inc", b"just words\n"))
        self.assertEqual(profile.language("app/cbl/PROG", "       IDENTIFICATION DIVISION.\n".encode()), "COBOL")  # a member with no extension

    def test_told_overrides_found(self):
        told = self.of("mixed", told="java")
        self.assertEqual((told["family"], told["found"], told["told"]), ("java", "mixed", "java"))
        self.assertEqual(told["words"]["languages"], "Java")
        self.assertTrue(profile.summary(told).startswith("java (told; found mixed): "))

    def test_the_archive_and_the_folder_agree(self):
        root = stacks.write(Path(self.tmp.name) / "zip", stacks.JAVA_WEB)
        archive = Path(self.tmp.name) / "java.zip"
        with zipfile.ZipFile(archive, "w") as z:
            for p in sorted(root.rglob("*")):
                if p.is_file():
                    z.write(p, p.relative_to(root).as_posix())
        self.assertEqual(profile.profile_archive(archive), profile.profile_folder(root))


class RecordedTest(unittest.TestCase):
    def setUp(self):
        signin = mock.patch.object(commands, "claude_signin", return_value=None)  # P2-17: as signed in, whatever this machine is
        signin.start()
        self.addCleanup(signin.stop)
        aws = mock.patch.object(commands, "aws_signin", return_value=None)  # P2-18: the same for the AWS profile
        aws.start()
        self.addCleanup(aws.stop)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.source = stacks.write(Path(self.tmp.name) / "source", stacks.MIXED)
        self.folder = RunFolder(Path(self.tmp.name) / "run")

    def take(self, **state):
        self.folder.update(project="demo", source=str(self.source), mode="autonomous", status="RUNNING", stage="snapshot", **state)
        no_git = lambda argv, env, timeout, data: subprocess.CompletedProcess(argv, 1, "", "")  # noqa: E731 - a plain folder
        snapshot.take(self.folder, str(self.source), None, runner=no_git)
        return self.folder.load(profile.FILE)

    def test_recorded_after_the_snapshot_shown_by_status_and_the_reports(self):
        found = self.take()
        self.assertEqual(found["family"], "mixed")
        out = io.StringIO()
        with mock.patch.object(commands, "find_run", return_value=self.folder), contextlib.redirect_stdout(out):
            commands.status(type("Args", (), {"run": None})())
        self.assertIn("Stack", out.getvalue())
        self.assertIn("mixed: C# 4 files, Java 3 files, PHP 2 files; ui 1, routes 2, jobs 1, data 3", out.getvalue().replace("\n", ""))
        self.assertNotIn("Package check", out.getvalue())  # what AWS Transform makes of it matters for mainframe code only
        self.assertEqual(build._stack(self.folder), profile.summary(found))
        self.assertEqual(build._package(self.folder), {})

    def test_legacy_recorded_on_the_run_is_what_the_profile_is_told(self):
        found = self.take(legacy="dotnet")
        self.assertEqual((found["family"], found["found"]), ("dotnet", "mixed"))

    def test_the_legacy_option(self):
        args = cli.parser().parse_args(["run", "--source", "x", "--tools", "claude", "--legacy", "java"])
        self.assertEqual(args.legacy, "java")
        with mock.patch.object(commands, "start_claude_only", return_value=0) as start:
            commands.run(args)
        self.assertEqual(start.call_args.kwargs["legacy"], "java")


if __name__ == "__main__":
    unittest.main()
