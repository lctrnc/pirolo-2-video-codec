// x264 con mirada al futuro: x4 f W H crf preset salida.264
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <x264.h>
int main(int c,char**v){int W=atoi(v[2]),H=atoi(v[3]);x264_param_t p;x264_param_default_preset(&p,v[5],"psnr");p.i_width=W;p.i_height=H;p.i_csp=X264_CSP_I420;p.i_fps_num=60;p.i_fps_den=1;p.i_threads=1;p.i_log_level=X264_LOG_ERROR;p.rc.i_rc_method=X264_RC_CRF;p.rc.f_rf_constant=atof(v[4]);p.i_keyint_max=600;p.b_annexb=1;p.b_repeat_headers=1;x264_param_apply_profile(&p,"high");
auto*e=x264_encoder_open(&p);x264_picture_t in,o;x264_picture_alloc(&in,X264_CSP_I420,W,H);FILE*f=fopen(v[1],"rb"),*g=fopen(v[6],"wb");size_t s=0;int n=0,k;x264_nal_t*N;
auto put=[&](int r){if(r>0){fwrite(N[0].p_payload,1,r,g);s+=r;}};
for(;;n++){bool ok=true;for(int j=0;j<3&&ok;j++)for(int y=0;y<(j?H/2:H);y++)if(fread(in.img.plane[j]+y*in.img.i_stride[j],1,j?W/2:W,f)!=(size_t)(j?W/2:W)){ok=false;break;}if(!ok)break;in.i_pts=n;put(x264_encoder_encode(e,&N,&k,&in,&o));}
while(x264_encoder_delayed_frames(e))put(x264_encoder_encode(e,&N,&k,nullptr,&o));fclose(g);printf("%zu %d\n",s,n);}
