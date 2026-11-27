"""Read the Sentry org the demo reports to from sentry.json (its "target").

  python3 ci/sentry_target.py org            -> the org slug
  python3 ci/sentry_target.py dsn <project>  -> that project's DSN in the target org
"""
import json, os, sys

CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sentry.json")


def target():
    with open(CONFIG) as f:
        config = json.load(f)
    return config["target"], config["orgs"][config["target"]]


def dsn(project):
    org, settings = target()
    if project not in settings["projects"]:
        raise SystemExit(f"sentry.json: no {project} project for org {org}")
    p = settings["projects"][project]
    return f"https://{p['key']}@{settings['host']}/{p['id']}"


if __name__ == "__main__":
    if sys.argv[1:] == ["org"]:
        print(target()[0])
    elif len(sys.argv) == 3 and sys.argv[1] == "dsn":
        print(dsn(sys.argv[2]))
    else:
        raise SystemExit(__doc__)
