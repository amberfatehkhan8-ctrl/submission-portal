import xml.etree.ElementTree as ET, json, os, datetime

root = ET.parse("test-results.xml").getroot()
suite = root if root.tag == "testsuite" else root.find("testsuite")

total = int(suite.get("tests"))
failed = int(suite.get("failures")) + int(suite.get("errors"))
skipped = int(suite.get("skipped", 0))
passed = total - failed - skipped

tests = []
for tc in suite.iter("testcase"):
    bad = tc.find("failure") is not None or tc.find("error") is not None
    tests.append({"name": tc.get("name"), "status": "failed" if bad else "passed"})

report = {
    "student": "Amber Saba Gul",
    "reg_no": "SP23-BCS-062",
    "job": os.getenv("JOB_NAME"),
    "build_number": os.getenv("BUILD_NUMBER"),
    "agent": os.getenv("NODE_NAME"),
    "total": total,
    "passed": passed,
    "failed": failed,
    "overall_status": "PASSED" if failed == 0 else "FAILED",
    "tests": tests,
    "time": datetime.datetime.now().isoformat()
}
json.dump(report, open("test-report.json", "w"), indent=2)
print(report)