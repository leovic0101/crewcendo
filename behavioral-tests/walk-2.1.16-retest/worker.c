// Start QuickJS without host bindings, then deny OS access before reading a single test byte.
#include "quickjs.h"
#include <sys/resource.h>
#include <sys/socket.h>
#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
extern int sandbox_init(const char *,unsigned long long,char **);
int main(void){
 struct rlimit cpu={2,2},core={0,0};
 if(setrlimit(RLIMIT_CPU,&cpu)||setrlimit(RLIMIT_CORE,&core))return 10;
 JSRuntime *rt=JS_NewRuntime();
 if(!rt)return 20;
 JS_SetMemoryLimit(rt,8*1024*1024);
 JS_SetMaxStackSize(rt,256*1024);
 JSContext *ctx=JS_NewContext(rt);
 if(!ctx || sandbox_init("(version 1)(deny default)",0,NULL))return 11;
 if(open("/etc/hosts",O_RDONLY)!=-1||errno!=EPERM)return 12;
 if(open("/dev/null",O_WRONLY)!=-1||errno!=EPERM)return 13;
 int fd=socket(AF_INET,SOCK_STREAM,0);
 struct sockaddr_in addr={.sin_len=sizeof(addr),.sin_family=AF_INET,.sin_addr.s_addr=htonl(INADDR_LOOPBACK)};
 if(fd<0){if(errno!=EPERM)return 14;}
 else{
  if(connect(fd,(struct sockaddr*)&addr,sizeof(addr))!=-1||errno!=EPERM)return 14;
  close(fd);
 }
 if(fork()!=-1||errno!=EPERM)return 15;
 char src[32768]={0};
 size_t n=fread(src,1,sizeof(src),stdin);
 if(!n||n>=sizeof(src)||!feof(stdin))return 16;
 JSValue result=JS_Eval(ctx,src,n,"checks",JS_EVAL_TYPE_GLOBAL);
 if(JS_IsException(result))return 17;
 if(JS_IsArray(ctx,result)!=1)return 18;
 // No object coercion, string conversion or JavaScript serialization.
 int values[8];
 for(int i=0;i<8;i++){
  JSValue item=JS_GetPropertyUint32(ctx,result,i);
  if(i>=6){
   if(!JS_IsBool(item))return 19;
   values[i]=JS_VALUE_GET_BOOL(item);
  }else{
   if(JS_VALUE_GET_TAG(item)!=JS_TAG_INT)return 19;
   values[i]=JS_VALUE_GET_INT(item);
  }
 }
 printf("[%d,%d,%d,%d,%d,%d,%s,%s]\n",values[0],values[1],values[2],values[3],values[4],values[5],
        values[6]?"true":"false",values[7]?"true":"false");
 fflush(stdout);_exit(0);
}
