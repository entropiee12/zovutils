#ifndef ZOVUTILS_PLATFORM_DEVICE_H
#define ZOVUTILS_PLATFORM_DEVICE_H

#include <stdint.h>
#include <sys/types.h>

#if defined(__linux__)
#include <sys/sysmacros.h>
#endif

static inline dev_t zov_mknod_device_number(uint32_t maj, uint32_t min) {
#if defined(__APPLE__)
#ifdef makedev
    return makedev(maj, min);
#else
    /* Match the Darwin SDK's 8-bit major, 24-bit minor encoding. */
    return (dev_t)((maj << 24) | min);
#endif
#elif defined(__linux__)
    return makedev(maj, min);
#else
    (void)maj;
    (void)min;
    return (dev_t)0;
#endif
}

#endif
