#include "../../src/shared/platform_device.h"

int main(void) {
#if defined(__APPLE__)
    /* The SDK packs an 8-bit major and 24-bit minor into dev_t. */
    const dev_t device = zov_mknod_device_number(0x123u, 0x00abcdefu);
    const uint32_t encoded = (uint32_t) device;
    const uint32_t decoded_major = (encoded >> 24) & 0xffu;
    const uint32_t decoded_minor = encoded & 0x00ffffffu;
    if (encoded != 0x23abcdefu || decoded_major != 0x23u ||
        decoded_minor != 0x00abcdefu) {
        return 1;
    }
#endif
    return 0;
}
