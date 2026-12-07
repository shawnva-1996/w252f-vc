"""Synthetic-only 12-second shot selection and media replacement smoke test.
Creates test clips with FFmpeg, selects with sde_core, trims, joins and probes.
Does not represent real editorial quality, Gemini calibration or Mac performance.
"""
import json
import subprocess
import time
from pathlib import Path
from sde_core import rank, WEIGHTS


def run(*args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))


def main():
    start=time.monotonic()
    root=Path(__file__).resolve().parent/'smoke_output';root.mkdir(exist_ok=True)
    specs=[('opening','S01','0x916b32','DETAIL'),('action','S03','0x903e37','ACTION'),('finale','S06','0x2d6650','GROUP')]
    pieces=[];edl=[]
    for name,segment,color,label in specs:
        src=root/(name+'_source.mp4');out=root/(name+'_trim.mp4')
        run('ffmpeg','-y','-v','error','-f','lavfi','-i',f'color=c={color}:s=640x360:r=30:d=6','-vf',f"drawtext=text='SYNTHETIC TEST - {label}':fontcolor=white:fontsize=28:x=(w-tw)/2:y=(h-th)/2",'-an','-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv420p',str(src))
        actual=float(probe(src)['format']['duration'])
        good={'media_id':name,'segment':segment,'permission':True,'decode_ok':True,'authentic':True,'private_material':False,'winner_reveal':False,'source_duration':actual,'in_s':1,'out_s':5,'severe_defect':False,'ratings':dict.fromkeys(WEIGHTS,5),'framing':'wide','team_verified':True}
        # Authentic here means known provenance of synthetic rehearsal media, not actual event footage.
        bad={**good,'media_id':name+'_wrong','segment':'WRONG'}
        selected=rank([bad,good],{'segment':segment,'min_source_s':4})[0]
        run('ffmpeg','-y','-v','error','-ss',str(selected['in_s']),'-i',str(src),'-t','4','-an','-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv420p',str(out))
        pieces.append(out);edl.append({'segment':segment,**selected})
    concat=root/'concat.txt';concat.write_text(''.join(f"file '{p.name}'\n" for p in pieces))
    master=root/'SYNTHETIC_REHEARSAL_NOT_EVENT.mp4'
    run('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(master))
    metadata=probe(master);video=metadata['streams'][0];duration=float(metadata['format']['duration'])
    assert abs(duration-12)<.04 and int(video['nb_frames'])==360 and video['avg_frame_rate']=='30/1'
    report={'status':'PASS','synthetic_only':True,'duration_s':duration,'frames':int(video['nb_frames']),'resolution':[video['width'],video['height']],'fps':video['avg_frame_rate'],'elapsed_seconds':round(time.monotonic()-start,2),'edl':edl,'limitations':'No real footage, audio, Gemini or M4 benchmark.'}
    (root/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))

if __name__=='__main__':main()
