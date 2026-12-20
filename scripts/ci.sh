#!/bin/sh
# Runs inside the debian:13 container. Usage: ci.sh check|build
set -eu
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
case "${1:-}" in
check)
	apt-get install -y -qq python3 > /dev/null
	python3 scripts/build.py --check
	;;
build)
	apt-get install -y -qq debhelper dpkg-dev > /dev/null
	version=$(sed -n '1s/.*(\(.*\)).*/\1/p' debian/changelog)
	chmod +x debian/rules
	dpkg-buildpackage -b -us -uc
	mkdir -p out
	cp "../nexonix-icons_${version}_all.deb" out/nexonix-icons.deb
	;;
*)
	echo "usage: ci.sh check|build" >&2
	exit 1
	;;
esac
