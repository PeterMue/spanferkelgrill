import bpy,json,math,sys,numpy as np
from mathutils import Vector
a=sys.argv[sys.argv.index("--")+1:]; W,H,SP,OUT=int(a[0]),int(a[1]),int(a[2]),a[3]
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; D=ROOT+"tools/work/render/"
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,col,met=0,ro=.5,em=0,emc=None,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=next(x for x in m.node_tree.nodes if x.type=="BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value=(*col,1); p.inputs["Metallic"].default_value=met; p.inputs["Roughness"].default_value=ro
    if em: p.inputs["Emission Color"].default_value=(*(emc or col),1); p.inputs["Emission Strength"].default_value=em
    for q,v in k.items(): p.inputs[q.replace("_"," ")].default_value=v
    return m,p
def noise(m,p,scale,stretch,lo,hi,bump=0):
    t=m.node_tree; n=t.nodes; l=t.links; tc=n.new("ShaderNodeTexCoord"); mp=n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=stretch; no=n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=scale; no.inputs["Detail"].default_value=6
    r=n.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.3; r.inputs["From Max"].default_value=.7; r.inputs["To Min"].default_value=lo; r.inputs["To Max"].default_value=hi
    l.new(tc.outputs["Object"],mp.inputs[0]); l.new(mp.outputs[0],no.inputs["Vector"]); l.new(no.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs["Roughness"])
    if bump: b=n.new("ShaderNodeBump"); b.inputs["Strength"].default_value=bump; b.inputs["Distance"].default_value=.0004; l.new(no.outputs[0],b.inputs["Height"]); l.new(b.outputs[0],p.inputs["Normal"])
M={}
m,p=mat("alu",(.78,.79,.80),1,.33); noise(m,p,3,(1,1,1),.29,.37); M["Aluminum"]=m
m,p=mat("inox",(.70,.69,.67),1,.24); noise(m,p,3,(1,1,1),.2,.27); M["Stainless"]=m
M["Steel"]=mat("steel",(.055,.055,.06),.4,.5)[0]; M["Black"]=mat("black",(.012,.012,.013),0,.38)[0]; M["White"]=mat("white",(.8,.79,.76),0,.3)[0]; M["Brass"]=mat("brass",(.8,.55,.22),1,.28)[0]; M["Red"]=mat("red",(.55,.02,.015),0,.35)[0]; M["Blue"]=mat("blue",(.02,.08,.35),0,.4)[0]
M["glass"]=mat("glass",(1,1,1),0,.03,Transmission_Weight=1.0,IOR=1.5)[0]
# glowing ceramic: fine cell pattern
m,p=mat("glow",(.35,.1,.04),0,.8); t=m.node_tree; n,l=t.nodes,t.links; tc=n.new("ShaderNodeTexCoord"); vo=n.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=170; vo.inputs["Randomness"].default_value=.0; r=n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.15; r.color_ramp.elements[0].color=(1,.30,.02,1); r.color_ramp.elements[1].position=.6; r.color_ramp.elements[1].color=(.9,.16,.008,1); no=n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=9; mr=n.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=.3; mr.inputs["From Max"].default_value=.7; mr.inputs["To Min"].default_value=2.6; mr.inputs["To Max"].default_value=5
l.new(tc.outputs["Object"],vo.inputs["Vector"]); l.new(vo.outputs["Distance"],r.inputs[0]); l.new(r.outputs[0],p.inputs["Emission Color"]); l.new(tc.outputs["Object"],no.inputs["Vector"]); l.new(no.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],p.inputs["Emission Strength"]); M["glow"]=m
M["pilot"]=mat("pilot",(1,.05,.02),0,.3,6)[0]; M["lamp"]=mat("lamp",(1,.8,.55),0,.4,25,(1,.78,.5))[0]
blob=open(D+"mesh.bin","rb").read(); off=0
for cn,bn,nv,ni,ap in json.load(open(D+"mesh.json")):
    v=np.frombuffer(blob,"<f4",nv,off).reshape(-1,3)*.01; off+=nv*4; f=np.frombuffer(blob,"<i4",ni,off).reshape(-1,3); off+=ni*4
    if "iglet" in cn: continue
    k=("glow" if bn.startswith("Ceramic") else "glass" if "Glass" in bn else "lamp" if bn.startswith("LED lamp") else "pilot" if bn=="Indicator lamp" else "White" if bn=="Speed knob" else next((q for q in ("Aluminum","Stainless","Black","White","Brass","Red","Blue","Steel") if q in ap),"Steel"))
    if bn.startswith(("Bearing carrier","Frame left","Frame partition")): k="Steel"
    me=bpy.data.meshes.new(bn); me.from_pydata(v.tolist(),[],f.tolist()); me.materials.append(M[k]); ob=bpy.data.objects.new(bn,me); sc.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob
    ob.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=1e-6); bpy.ops.object.mode_set(mode="OBJECT"); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28)); ob.select_set(False)
# wooden table of planks
wd,p=mat("wood",(.2,.1,.05),0,.5); t=wd.node_tree; n,l=t.nodes,t.links; tc=n.new("ShaderNodeTexCoord"); oi=n.new("ShaderNodeObjectInfo"); mp=n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1.1,16,16); ad=n.new("ShaderNodeVectorMath"); mu=n.new("ShaderNodeVectorMath"); mu.operation="SCALE"; mu.inputs[0].default_value=(37,11,5); l.new(oi.outputs["Random"],mu.inputs["Scale"]); no=n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=2.6; no.inputs["Detail"].default_value=9; no.inputs["Distortion"].default_value=.6
r=n.new("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(.075,.034,.015,1); e[1].position=.72; e[1].color=(.33,.17,.075,1); hs=n.new("ShaderNodeHueSaturation"); mr=n.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value=.7; mr.inputs["To Max"].default_value=1.2; b=n.new("ShaderNodeBump"); b.inputs["Strength"].default_value=.25; b.inputs["Distance"].default_value=.002
l.new(tc.outputs["Object"],ad.inputs[0]); l.new(mu.outputs[0],ad.inputs[1]); l.new(ad.outputs[0],mp.inputs[0]); l.new(mp.outputs[0],no.inputs["Vector"]); l.new(no.outputs[0],r.inputs[0]); l.new(r.outputs[0],hs.inputs["Color"]); l.new(oi.outputs["Random"],mr.inputs[0]); l.new(mr.outputs[0],hs.inputs["Value"]); l.new(hs.outputs[0],p.inputs["Base Color"]); l.new(no.outputs[0],b.inputs["Height"]); l.new(b.outputs[0],p.inputs["Normal"])
for i in range(17):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(.76,-1.5+i*.146,-.072-.02)); q=bpy.context.object; q.scale=(6.5,.142,.04); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); q.data.materials.append(wd); bv=q.modifiers.new("b","BEVEL"); bv.width=.004; bv.segments=3
# world: blurred surroundings
wo=bpy.data.worlds.new("w"); sc.world=wo; wo.use_nodes=True; t=wo.node_tree; n,l=t.nodes,t.links; bg=next(x for x in n if x.type=="BACKGROUND"); env=n.new("ShaderNodeTexEnvironment"); env.image=bpy.data.images.load(bpy.utils.resource_path("LOCAL")+"/datafiles/studiolights/world/"+(a[5] if len(a)>5 else "forest")+".exr"); mp=n.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(0,0,math.radians(float(a[4]) if len(a)>4 else 0)); tc=n.new("ShaderNodeTexCoord"); env.interpolation="Cubic"; wn=n.new("ShaderNodeTexWhiteNoise"); sb=n.new("ShaderNodeVectorMath"); sb.operation="SUBTRACT"; sb.inputs[1].default_value=(.5,.5,.5); sk=n.new("ShaderNodeVectorMath"); sk.operation="SCALE"; sk.inputs["Scale"].default_value=.05; av=n.new("ShaderNodeVectorMath"); sv=n.new("ShaderNodeVectorMath"); sv.operation="SCALE"; sv.inputs["Scale"].default_value=9173.0; l.new(tc.outputs["Generated"],sv.inputs[0]); l.new(sv.outputs[0],wn.inputs["Vector"]); l.new(wn.outputs["Color"],sb.inputs[0]); l.new(sb.outputs[0],sk.inputs[0]); l.new(tc.outputs["Generated"],av.inputs[0]); l.new(sk.outputs[0],av.inputs[1]); l.new(av.outputs[0],mp.inputs[0]); l.new(mp.outputs[0],env.inputs[0]); l.new(env.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(a[6]) if len(a)>6 else .6
def area(loc,tgt,size,pw,col):
    L=bpy.data.lights.new("a","AREA"); L.size=size; L.energy=pw; L.color=col; o=bpy.data.objects.new("a",L); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); o.visible_camera=False; sc.collection.objects.link(o)
area((-1.6,-2.0,2.0),(.7,.2,.2),1.4,52,(1,.93,.84)); area((2.8,-.9,1.5),(.9,.2,.3),1.0,15,(.75,.86,1)); area((.8,1.9,1.7),(.8,.3,.4),1.2,40,(1,.8,.6))
S=bpy.data.lights.new("s","SPOT"); S.energy=22; S.color=(1,.82,.6); S.spot_size=math.radians(62); S.spot_blend=.6; S.shadow_soft_size=.02; o=bpy.data.objects.new("s",S); o.location=(.164,.07,.445); o.rotation_euler=(Vector((.95,.27,.2))-o.location).to_track_quat("-Z","Y").to_euler(); sc.collection.objects.link(o)
c=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",c); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(-.52,-2.2,.56); cam.rotation_euler=(Vector((.735,.22,.235))-cam.location).to_track_quat("-Z","Y").to_euler(); c.lens=49; c.dof.use_dof=True; c.dof.focus_distance=(Vector((.55,0,.25))-cam.location).length; c.dof.aperture_fstop=5.6
sc.render.engine="CYCLES"; pr=bpy.context.preferences.addons["cycles"].preferences
try:
    pr.compute_device_type="METAL"; pr.get_devices(); [setattr(x,"use",True) for x in pr.devices]; sc.cycles.device="GPU"
except Exception as ex: print("GPU",ex)
sc.cycles.samples=SP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=10; sc.cycles.sample_clamp_indirect=6; sc.view_settings.view_transform="AgX"
for q in ("AgX - Medium High Contrast","Medium High Contrast"):
    try: sc.view_settings.look=q; break
    except TypeError: pass
sc.view_settings.exposure=.3; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.image_settings.file_format="JPEG"; sc.render.image_settings.quality=93; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True); print("DONE",sc.cycles.device)
