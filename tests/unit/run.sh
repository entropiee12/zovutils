#!/bin/sh
set -eu

ZOVC=${ZOVC:-zovc}
"$ZOVC" test src/shared/numbers.zov
"$ZOVC" test

if [ "$(uname -s)" = Darwin ]; then
	test_build_dir=$(mktemp -d)
	trap 'rm -rf "$test_build_dir"' EXIT
	cc -std=c99 -Wall -Wextra -Werror -pedantic \
		tests/unit/platform_stat_device.c \
		-o "$test_build_dir/platform_stat_device"
	"$test_build_dir/platform_stat_device"
	cc -std=c99 -Wall -Wextra -Werror -pedantic \
		tests/unit/platform_od_long_double.c \
		-o "$test_build_dir/platform_od_long_double"
	"$test_build_dir/platform_od_long_double"
fi
