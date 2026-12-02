#ifndef ZOVUTILS_PLATFORM_MKTEMP_H
#define ZOVUTILS_PLATFORM_MKTEMP_H

#include <stdlib.h>

#ifdef __APPLE__
/* Darwin exports mkdtemp but hides the declaration in strict POSIX mode. */
extern char *mkdtemp(char *);
#endif

static inline int zov_make_temp_directory(char *path) {
    return mkdtemp(path) != NULL;
}

#endif
