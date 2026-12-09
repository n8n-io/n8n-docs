#!/usr/bin/env bash
# Temporary copy of n8n-io/DocOps tools/node-version-history (DocOps commit 79b9e1c, with the fixes from DocOps#231), so Conveyor can run it.
# Do not edit it here: change the DocOps copy. Remove this folder once Conveyor can read DocOps (DOC-2751).
#
# Installs the n8n packages that one n8n release ships, pinned to exact versions.
#
# Usage: ./install.sh <n8n-release>        for example ./install.sh 3.4.5
#
# The n8n release tag (n8n@3.4.5) pins its own package versions, which differ from the release
# number (n8n 3.4.5 ships n8n-nodes-base 3.4.4 and n8n-workflow 3.4.3). This script reads them from
# packages/<name>/package.json at the tag:
# - from the clone in $N8N_REPO, if set (run `git fetch --tags` there first),
# - otherwise from raw.githubusercontent.com.
# It then runs npm install --save-exact, so package.json records the pins, and stores the release in
# package.json config.n8nRelease. snapshot.js prints both in diff.md.
# --ignore-scripts skips native builds (isolated-vm fails on new Node.js releases). Loading node
# descriptions doesn't need them.
set -euo pipefail

REL="${1:-}"
if [ -z "$REL" ]; then
	echo "Usage: ./install.sh <n8n-release>, for example ./install.sh 3.4.5" >&2
	echo "Find the current release at https://github.com/n8n-io/n8n/releases/latest" >&2
	exit 1
fi
REL="${REL#n8n@}"
# Resolve a relative N8N_REPO from where the script was called, before changing directory.
if [ -n "${N8N_REPO:-}" ]; then
	N8N_REPO="$(cd "$N8N_REPO" && pwd)"
fi
cd "$(dirname "$0")"

read_version() {
	local pkg="$1" json
	if [ -n "${N8N_REPO:-}" ]; then
		json=$(git -C "$N8N_REPO" show "n8n@$REL:packages/$pkg/package.json") || {
			echo "No tag n8n@$REL in $N8N_REPO. Run git fetch --tags there." >&2
			exit 1
		}
	else
		json=$(curl -fsSL "https://raw.githubusercontent.com/n8n-io/n8n/n8n%40$REL/packages/$pkg/package.json") || {
			echo "Could not read packages/$pkg/package.json at n8n@$REL from GitHub." >&2
			exit 1
		}
	fi
	printf '%s' "$json" | node -e 'let s="";process.stdin.on("data",(d)=>(s+=d)).on("end",()=>console.log(JSON.parse(s).version))'
}

NODES_BASE=$(read_version nodes-base)
WORKFLOW=$(read_version workflow)
CORE=$(read_version core)
echo "n8n $REL ships n8n-nodes-base $NODES_BASE, n8n-workflow $WORKFLOW, n8n-core $CORE"

npm install --save-exact --ignore-scripts --no-fund --no-audit \
	"n8n-nodes-base@$NODES_BASE" "n8n-workflow@$WORKFLOW" "n8n-core@$CORE"
npm pkg set "config.n8nRelease=$REL"
echo "Installed. package.json now pins the packages of n8n $REL."
