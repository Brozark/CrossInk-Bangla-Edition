/* CrossInk 1a79aeb, X3 RV32IMC / ILP32. Acquire from the active app partition.
 * The caller holds the same recursive shaping mutex as the existing cache path.
 * Reuse the existing mapping handles and release routine. Slot 255 is outside
 * the writable cache slot range. The SD-card raster glyphs remain unchanged. */
typedef unsigned int u32;
typedef unsigned char u8;
typedef _Bool (*Reader)(void *,u32,u8 *,u32);
extern const u8 *original(u32,u32,Reader,void *);
extern const void *running(void);
extern int map_data(const void *,u32,u32,int,const u8 **,u32 *);
extern void unmap_data(u32);
typedef struct {const u8 *data; u32 handle; u32 size;} Backend;
typedef struct {const u8 *data; u32 handle; u8 slot;} Mapping;
extern Backend backend[8];
extern Mapping mapped[8];
extern u8 count;
#include "faces.h"
__attribute__((section(".text.bangla")))
const u8 *bangla(u32 key,u32 length,Reader read,void *ctx){
 u32 offset=0;
 if(key==REGKEY && length==REGSIZE) offset=REGADDR;
 if(key==BOLDKEY && length==BOLDSIZE) offset=BOLDADDR;
 if(offset && count<8){
  u32 i=0;
  while(i<8 && backend[i].data) i++;
  const void *app=running();
  const u8 *ptr=0;
  u32 handle=0;
  if(i<8 && app && map_data(app,offset,length,0,&ptr,&handle)==0){
   u32 hash=2166136261u;
   for(u32 j=0;j<length;j++) hash=(hash^ptr[j])*16777619u;
   if((hash|1u)==key){
    backend[i].data=ptr;backend[i].handle=handle;backend[i].size=length;
    mapped[count].data=ptr;mapped[count].handle=i;mapped[count].slot=255;
    count++;
    return ptr;
   }
   unmap_data(handle);
  }
 }
 return original(key,length,read,ctx);
}
