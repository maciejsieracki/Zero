from pathlib import Path
from PIL import Image, ImageChops, ImageFilter
import hashlib, json, shutil, sys, PIL
root=Path(__file__).resolve().parent
orig=Path('/tmp/zero-uj820-operator.SNcXL9')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
for name in ['base.png','MASK.png','TARGET-CROP.png','DONOR-CROP-RAW.png']:
    shutil.copyfile(orig/name,root/name)
base=Image.open(root/'base.png').convert('RGB')
mask=Image.open(root/'MASK.png').convert('L')
donor_path=root/'DONOR_IMAGEGEN_NATIVE.png'
assert sha(donor_path)=='1814dfd7f2756cd973e54554a37f257db6bd8f6cd6a3b8f7589e36b319137054'
donor=Image.open(donor_path).convert('RGB')
box=(1056,294,1440,510)
grid=base.copy()
grid.paste(donor.resize((384,216),Image.Resampling.LANCZOS),box[:2])
edge=ImageChops.multiply(mask,mask.filter(ImageFilter.GaussianBlur(1)))
edge.save(root/'EFFECTIVE_ALPHA.png')
out=Image.composite(grid,base,edge)
diff=ImageChops.difference(base,out)
changed=diff.convert('L',matrix=(1,1,1,0)).point(lambda v:255 if v else 0)
outside=ImageChops.multiply(changed,ImageChops.invert(mask.point(lambda v:255 if v else 0)))
assert outside.getbbox() is None
native=root/'E01_SC07_UJ8-20_start_v3_native.png'
hd=root/'E01_SC07_UJ8-20_start_v3.png'
out.save(native)
out.resize((1920,1080),Image.Resampling.LANCZOS).save(hd)
manifest={'shot':'UJ8-20 START','version':'v3','status':'awaiting independent evaluation','preceding_reviewed_version':'v2 / 2','literal_call':{'tool':'image_gen.imagegen','prompt':(root/'PROMPT.txt').read_text(),'references_in_order':['TARGET-CROP.png','DONOR-CROP-RAW.png'],'transparent_background':False,'seed':'not exposed'},'processing':{'pillow':PIL.__version__,'donor_native_size':donor.size,'donor_transform':'Lanczos, resize to 384x216 and place at native crop [1056,294,1440,510)','alpha':'multiply original MASK by GaussianBlur(original MASK, radius=1), Pillow ImageChops.multiply','base_size':base.size,'change_count':changed.histogram()[255],'change_bbox_xyxy_exclusive':changed.getbbox(),'changed_pixels_outside_mask':0,'export':'single full-frame RGB Lanczos resize to 1920x1080, no crop or padding','export_scale':[1920/1672,1080/941]},'source_version':'Historical donor used only as a reference in this new call.'}
manifest['source_version']='v2 historical original donor used as a visual reference. New generation, prompt, negative and processing recorded here belong to v3.'
manifest['sha256_files']={f.name:sha(f) for f in sorted(root.iterdir()) if f.is_file() and f.name!='MANIFEST.json'}
(root/'MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(native,sha(native),hd,sha(hd),changed.histogram()[255])
