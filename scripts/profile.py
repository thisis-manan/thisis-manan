"""The only file you need to edit.

From the repository root, after a change:

    .venv/bin/python scripts/build.py   # name, links, toolbox, footer
    .venv/bin/python scripts/oss.py     # pull requests; needs the network

The daily GitHub Action only reruns oss.py, so pin and exclude changes
show up on their own once this file is on the default branch.
A missing toolbox icon name stops build.py and lists the names it knows.
Those names live in scripts/icons.json.
"""

# --- You ---------------------------------------------------------------------

# GitHub login. The card lists merged pull requests by this user, outside
# repositories this user owns.
GITHUB_USER = "thisis-manan"

# Large name on the first card, and the line under it.
NAME = "Manan Agarwal"
ROLE = "Backend software engineer"


# --- Links -------------------------------------------------------------------
# Left to right. Each item is (url, label, filled).
# filled=True draws the dark button. Use mailto: for an email address.

LINKS = [
    ("https://www.linkedin.com/in/manan-agarwal-a97060280/", "Get in touch", True),
    ("https://www.linkedin.com/in/manan-agarwal-a97060280/", "LinkedIn", False),
    ("mailto:thisis.mananagarwal@gmail.com", "Email", False),
]


# --- Pull requests -----------------------------------------------------------

# How many pull requests to draw. The rest are one "+N more" row.
SHOWN = 10

# Repositories left out of the list entirely. One "owner/name" per line.
EXCLUDE_REPOS = [
    "mri-hslr/aurum",
    "firstcontributions/first-contributions",
]

# Optional extra CNCF organizations. The card already reads the public CNCF
# project list, so add a name here only when that list is missing one.
# The name is the GitHub organization, not the repository.
CNCF_ORGS = [
]

# Pinned merges, top to bottom. Each line is ("owner/name", number).
# Add a line to pin. Delete a line to unpin. Only merged pull requests count;
# a number that is not merged is skipped.
PINNED = [
    ("oras-project/oras", 2505),       # backup keeps referrers with each repository
    ("oras-project/oras", 2445),       # check an artifact together with its referrers
    ("oras-project/oras-go", 1865),    # keep client certificates off HTTPS proxies
    ("kyverno/kyverno", 17494),        # stop Helm prune from deleting legacy policy CRDs
    ("jaegertracing/jaeger", 10244),   # use resource attributes in shipped telemetry configs
]

# Heading on the pull-request card. The ✦ is drawn for you.
OSS_HEADING = "OSS Contributions"


# --- Toolbox -----------------------------------------------------------------
# Heading on the tools card. The ✦ is drawn for you.

TOOLBOX_HEADING = "Tech stack"

# One row per group: ("Group name", [("icon", "Label"), ...]).
# "icon" must be a name from scripts/icons.json, for example "go" or "docker".
# "Label" is the text shown next to the icon. Order inside a group is left to right.
STACK = [
    ("Languages", [("typescript", "TypeScript"), ("javascript", "JavaScript"), ("python", "Python")]),
    ("Frontend", [("react", "React"), ("nextdotjs", "Next.js"), ("tailwindcss", "Tailwind")]),
    ("Backend", [("nodedotjs", "Node.js"), ("express", "Express")]),
    ("Data", [("postgresql", "PostgreSQL"), ("mysql", "MySQL"), ("mongodb", "MongoDB")]),
    ("Platform", [("docker", "Docker"), ("kubernetes", "Kubernetes"), ("amazonaws", "AWS"), ("nginx", "NGINX")]),
    ("Tools", [("git", "Git"), ("github", "GitHub"), ("githubactions", "GitHub Actions"), ("npm", "npm")]),
]


# --- Footer ------------------------------------------------------------------
# One list per line of the sentence. A word that matches an icon name
# (such as "kubernetes") is drawn as that icon instead of text.

FOOTER_LINES = [
    ["Building", "backend", "systems"],
    ["and", "contributing", "to"],
    ["open", "source."],
]

# Same sentence in plain text, for people who do not see the image.
FOOTER_ALT = "Building backend systems and contributing to open source."


def search_query() -> str:
    """GitHub search used by the card and by the "view all" link. Keep them the same."""
    query = f"is:pr is:merged author:{GITHUB_USER} -user:{GITHUB_USER}"
    query += "".join(f" -repo:{repo}" for repo in EXCLUDE_REPOS)
    return query
