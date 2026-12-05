#!/usr/bin/env python3
"""Sklada pelne audio scen: tlo + dialogi (kopia historii ElevenLabs) + efekty (ECHO-084/085).
Uzycie: python3 narzedzia/zloz_audio_scen.py   (buduje Sceny 0, 1, 2 do media/scenaN/*_v2.mp3 + .json)"""
import json,subprocess,glob,os,re
H='media/elevenlabs_historia/'; T='media/elevenlabs_projekt/tla/'; X='media/dzwieki_dodatkowe/'
# Podmiany pojedynczych kwestii (nowe nagrania ElevenLabs): numer w historii -> plik
OVERRIDE={14:'media/elevenlabs_nowe/Michal_no_wez_odbierz_takeB.mp3'}  # ECHO-085: 'No weź, odbierz.' troskliwie
def hist(n): return OVERRIDE.get(n) or glob.glob(H+f'{n:03d}_*.mp3')[0]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def peak(p):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: (-?[\d.]+) dB',o).group(1))
PHONE='highpass=f=350,lowpass=f=3200,volume=2dB'
def build(out,total,bg,bg_gain,dialog_groups,events):
    inputs=[];chains=[];labels=[];meta=[]
    def add(path,start,trim=None,fade_out=0.0,fade_in=0.0,gain=None,target=None,filt=None,kind='efekt',who='',tempo=1.0):
        i=len(inputs);inputs.append(path)
        f=[]
        if trim: f.append(f'atrim=0:{trim},asetpts=PTS-STARTPTS')
        if filt: f.append(filt)
        g=gain if gain is not None else (target-peak(path) if target is not None else 0)
        if g: f.append(f'volume={g:.1f}dB')
        d=(trim or dur(path))/tempo
        if tempo!=1.0: f.append(f'atempo={tempo}')
        if fade_in: f.append(f'afade=t=in:d={fade_in}')
        if fade_out: f.append(f'afade=t=out:st={max(0,d-fade_out):.2f}:d={fade_out}')
        ms=round(start*1000); f.append(f'adelay={ms}|{ms}')
        chains.append(f'[{i}:a]'+','.join(f)+f'[e{i}]'); labels.append(f'[e{i}]')
        meta.append(dict(rodzaj=kind,plik=os.path.basename(path),postac=who,start_ms=ms,koniec_ms=round((start+d)*1000)))
    # tlo (wejscie 0) - petla
    inputs.append(bg)
    chains.append(f'[0:a]aloop=loop=-1:size=2000000000,atrim=0:{total},asetpts=PTS-STARTPTS,afade=t=in:d=1.5,afade=t=out:st={total-2}:d=2,volume={bg_gain}dB[bg]')
    for g0,seq in dialog_groups:
        t=g0;first=True
        for n,who,*opt in seq:
            gap=opt[0] if opt else 0.4
            if not first: t+=gap
            first=False
            filt=PHONE if who=='MARTA_TEL' else None
            p=hist(n); add(p,t,filt=filt,kind='dialog',who=who.replace('_TEL',''),target=(-12 if n in OVERRIDE else None))
            t+=dur(p)
    for e in events: add(**e)
    fc=';'.join(chains)+';[bg]'+''.join(labels)+f'amix=inputs={len(labels)+1}:normalize=0:duration=first[o]'
    cmd=['ffmpeg','-loglevel','error','-y']
    for p in inputs: cmd+=['-i',p]
    subprocess.check_call(cmd+['-filter_complex',fc,'-map','[o]','-t',str(total),'-c:a','libmp3lame','-b:a','128k',out])
    json.dump({'opis':'Pelne audio sceny: tlo + dialogi + efekty (ECHO-084/085)','lacznie_s':total,'tlo':os.path.basename(bg),'zdarzenia':meta},open(out.replace('.mp3','.json'),'w'),ensure_ascii=False,indent=1)
    print(out,round(dur(out),1),'s',len(meta),'zdarzen')
def fx(name,start,**k): return dict(path=X+name+'.mp3',start=start,**k)
import sys
ONLY=set(sys.argv[1:])
if __name__=='__main__':
    # Scena 0 (62 s): tlo A+C + pianino + pad
    if not ONLY or '0' in ONLY: build('media/scena0/SCENA0_audio_pelne_v2.mp3',62,'media/scena0/tlo/tlo_scena0_A_C_62s.mp3',0,[],[
      fx('S0_pianino_A4',2.0,target=-14,kind='muzyka'),fx('S0_pianino_A4',6.0,target=-14,kind='muzyka'),
      fx('S0_pianino_Bb4',11.0,target=-14,kind='muzyka'),
      fx('S0_pianino_A4',22.5,target=-16,kind='muzyka'),fx('S0_pianino_A4',23.7,target=-16,kind='muzyka'),
      fx('S0_pianino_A4',31.0,target=-18,kind='muzyka'),fx('S0_pianino_A4',42.0,target=-12,kind='muzyka'),
      fx('S0_pad_Amoll',29.5,target=-30,fade_in=4,fade_out=3,kind='muzyka')])
    # Scena 1 (79 s)
    if not ONLY or '1' in ONLY: build('media/scena1/SCENA1_audio_FINAL.mp3',79,T+'S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3',-4,
      [(19.5,[(6,'KAROLINA'),(8,'MICHAL'),(12,'KAROLINA'),(16,'MICHAL')]),
       (39.5,[(7,'KAROLINA'),(14,'MICHAL'),(11,'KAROLINA'),(18,'MARTA_TEL',-0.35),(13,'KAROLINA',-0.3),(10,'MARTA_TEL')]),
       (61.5,[(9,'MICHAL'),(17,'KAROLINA')])],[
      fx('S1_smiech_Karolina_krotki_delikatny',36.4,target=-14),
      dict(path='media/elevenlabs_nowe/Michal_smiech_delikatny_takeA.mp3',start=36.6,target=-17),  # ECHO-087: cichy smiech Michala (take A)
      fx('S1_telefon_wibracja',38.2,target=-12),
      fx('S1_smiech_Karolina_krotki_delikatny',70.2,target=-14)])
    # Scena 2 (61 s)
    if not ONLY or '2' in ONLY: build('media/scena2/SCENA2_audio_pelne_v2.mp3',61,T+'S6_tlo_PSE_2026-12-05T09-01-58.mp3',-4,
      [(10.5,[(22,'TOMEK'),(28,'MARTA'),(21,'TOMEK')]),(23.5,[(24,'MARTA'),(30,'TOMEK')]),(39.0,[(26,'MARTA'),(31,'TOMEK'),(23,'MARTA')])],[
      fx('S2_kroki_sala',11.0,trim=3.5,fade_out=0.8,target=-20),fx('S2_krzeslo',13.9,target=-18),
      fx('S2_szafa_drzwiczki',35.6,target=-16),fx('S2_kroki_sala',49.6,trim=4.0,fade_out=1.0,target=-20),
      fx('S2_krzeslo',57.0,target=-18)])
