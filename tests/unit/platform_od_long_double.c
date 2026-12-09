#include <float.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#include "../../src/shared/platform_od.h"

#if defined(__x86_64__) && defined(__BYTE_ORDER__) \
    && __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__ \
    && LDBL_MANT_DIG == 64 && LDBL_MAX_EXP == 16384
typedef char assert_x87_storage_is_16_bytes[sizeof(long double) == 16 ? 1 : -1];
int main(void) {
    unsigned char unnormal[16] = {
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16
    };
    unsigned char negative_unnormal[16] = {
        1, 2, 3, 4, 5, 6, 7, 8, 9, 0x8a, 11, 12, 13, 14, 15, 16
    };
    unsigned char normal[16] = {
        0, 0, 0, 0, 0, 0, 0, 0x80, 0xff, 0x3f, 0, 0, 0, 0, 0, 0
    };
    unsigned char subnormal[16] = {
        1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    };
    unsigned char infinity[16] = {
        0, 0, 0, 0, 0, 0, 0, 0x80, 0xff, 0x7f, 0, 0, 0, 0, 0, 0
    };
    char actual[128];
    char expected[128];
    long double value;

    zov_od_format_long_double_bytes(unnormal, sizeof unnormal, 0, actual, sizeof actual);
#if defined(__APPLE__)
    if (strcmp(actual, "nan") != 0) return 1;
#else
    memcpy(&value, unnormal, sizeof value);
    zov_od_long_double_text(value, expected, sizeof expected);
    if (strcmp(actual, expected) != 0) return 1;
#endif
    zov_od_format_long_double_bytes(negative_unnormal, sizeof negative_unnormal, 0, actual, sizeof actual);
#if defined(__APPLE__)
    if (strcmp(actual, "nan") != 0) return 2;
#else
    memcpy(&value, negative_unnormal, sizeof value);
    zov_od_long_double_text(value, expected, sizeof expected);
    if (strcmp(actual, expected) != 0) return 2;
#endif

    memcpy(&value, infinity, sizeof value);
    zov_od_long_double_text(value, expected, sizeof expected);
    zov_od_format_long_double_bytes(infinity, sizeof infinity, 0, actual, sizeof actual);
    if (strcmp(actual, expected) != 0 || strcmp(actual, "inf") != 0) return 3;

    memcpy(&value, normal, sizeof value);
    zov_od_long_double_text(value, expected, sizeof expected);
    zov_od_format_long_double_bytes(normal, sizeof normal, 0, actual, sizeof actual);
    if (strcmp(actual, expected) != 0 || strcmp(actual, "1") != 0) return 4;

    memcpy(&value, subnormal, sizeof value);
    zov_od_long_double_text(value, expected, sizeof expected);
    zov_od_format_long_double_bytes(subnormal, sizeof subnormal, 0, actual, sizeof actual);
    if (strcmp(actual, expected) != 0 || strcmp(actual, "4e-4951") != 0) return 5;
    return 0;
}
#else
int main(void) { return 0; }
#endif
