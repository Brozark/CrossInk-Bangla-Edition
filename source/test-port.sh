#!/bin/bash
# Test the optional C++ port with the upstream native partition scenarios.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cd "$1"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/lib/EpdFont"
cp lib/EpdFont/FlashBlobCache.cpp "$tmp/lib/EpdFont/"
patch -d "$tmp" -p1 < "$here/CrossInk-v2.1.0.patch"
python3 "$here/generate.py" "$tmp"
flags=(-std=c++20 -DSIMULATOR=1 -UNDEBUG -Itest/flash_blob_cache/stubs -Ilib/EpdFont -Ilib/HalFlashPartition -Ilib/HyphenationPack -Ilib/Memory "$tmp/lib/EpdFont/FlashBlobCache.cpp" lib/HalFlashPartition/HalFlashPartition.cpp lib/HyphenationPack/HyphenationPack.cpp)
g++ "${flags[@]}" test/flash_blob_cache/FlashBlobCachePartitionTest.cpp -o "$tmp/tests"
for mode in free occupied corrupt transient shrink; do "$tmp/tests" "$mode"; echo "$mode passed"; done
cat >"$tmp/test.cpp" <<'CPP'
#include "FlashBlobCache.h"
#include "Fnv1a.h"
#include <cassert>
int main(){
 for(int i=0;i<100;i++) {
  auto key=i%2 ? 0xf8c6dfedu : 0xf7a7fea7u;
  auto len=i%2 ? 23372u : 23444u;
  auto ptr=FlashBlobCache::acquire(key,len,nullptr,nullptr);
  assert(ptr && fnv1a::hash(ptr,len)==key);
  FlashBlobCache::release(const_cast<uint8_t*>(ptr));
  assert(!FlashBlobCache::acquire(key,len-1,nullptr,nullptr));
 }
}
CPP
g++ "${flags[@]}" "$tmp/test.cpp" -o "$tmp/bn"
"$tmp/bn"
echo '100 alternating face lookups/releases and size mismatch checks passed'
