#!/usr/bin/env bash
# GitHub-hosted Ubuntu 24.04 x64. Verify release assets before extraction.
set -euo pipefail
case "${1:?expected node, python or trivy}" in
  node)
    asset=actions/node-versions/releases/download/24.24.0-48338632632/node-24.24.0-linux-x64.tar.gz
    sha=83a2e31d5107f34a622860dedfcd67bf7161ce60138704f3c5b95b4de774fc7c
    ;;
  python)
    asset=actions/python-versions/releases/download/3.13.18-40336726450/python-3.13.18-linux-24.04-x64.tar.gz
    sha=683005a1465d94d40045f6a1a6eb316885b5f08d3360f7922b44ef58a14a9eed
    ;;
  trivy)
    asset=aquasecurity/trivy/releases/download/v0.77.0/trivy_0.77.0_Linux-64bit.tar.gz
    sha=c9504e6ff8184b91e8e7266c84ad8538f76347f1e5488e07cb083855883cd9a6
    ;;
  *) exit 2 ;;
esac

dir=$(mktemp -d "$RUNNER_TEMP/$1.XXXXXXXX")
cd "$dir"
curl --fail --silent --show-error --location --proto '=https' --retry 3 "https://github.com/$asset" -o tool.tar.gz
echo "$sha  tool.tar.gz" | sha256sum --check
if [[ $1 == trivy ]]; then
  mkdir bin
  tar -xzf tool.tar.gz -C bin trivy
else
  tar -xzf tool.tar.gz
fi
rm tool.tar.gz
echo "$dir/bin" >> "$GITHUB_PATH"
if [[ $1 == python ]]; then
  # Keep uv on the verified patch release.
  ln -s python3.13 bin/python
  echo "LD_LIBRARY_PATH=$dir/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" >> "$GITHUB_ENV"
  echo "UV_PYTHON=$dir/bin/python3.13" >> "$GITHUB_ENV"
  echo "UV_PYTHON_DOWNLOADS=never" >> "$GITHUB_ENV"
fi
