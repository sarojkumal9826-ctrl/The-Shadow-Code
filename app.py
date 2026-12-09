import streamlit as st
import streamlit.components.v1 as components
import random

st.set_page_config(page_title="THE SHADOW CODE", page_icon="🌌", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Inter:wght@400;600;700&display=swap');
html, body, [data-testid="stAppViewContainer"] { background:#050611; color:#eef1ff; }
[data-testid="stHeader"] { background:rgba(0,0,0,0); }
h1, h2, h3 { font-family:Orbitron, sans-serif !important; letter-spacing:1.5px; }
.block-container { padding-top:1.2rem; max-width:1100px; }
.hero { text-align:center; padding:14px 8px 4px; }
.kicker { color:#9b8cff; letter-spacing:5px; font-size:12px; font-weight:700; }
.hero h1 { font-size:clamp(28px,6vw,54px); margin:6px 0; color:#fff; text-shadow:0 0 18px #7b3cff, 0 0 38px #00d9ff; }
.sub { color:#aeb6d9; font-size:14px; }
.panel { background:linear-gradient(135deg,rgba(18,22,48,.94),rgba(8,10,24,.96)); border:1px solid rgba(125,105,255,.35); border-radius:18px; padding:16px; box-shadow:0 0 24px rgba(88,54,255,.12); }
.stat { color:#9ca8d7; font-size:12px; text-transform:uppercase; letter-spacing:2px; }
.value { color:#fff; font-family:Orbitron,sans-serif; font-size:25px; }
div.stButton > button { width:100%; border-radius:12px; border:1px solid #6b57ff; background:linear-gradient(90deg,#4424a8,#087c9e); color:white; font-weight:800; min-height:48px; }
div.stButton > button:hover { border-color:#54e8ff; color:white; box-shadow:0 0 18px #4d38d8; }
small { color:#aab3d5; }
</style>
""", unsafe_allow_html=True)

if "level" not in st.session_state:
    st.session_state.level = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "solved" not in st.session_state:
    st.session_state.solved = []
if "message" not in st.session_state:
    st.session_state.message = "The portal is waiting. Decode the first signal."

puzzles = [
    {"q":"I have keys, but open no doors. I have space, but no room. What am I?",
     "opts":["A map","A keyboard","A galaxy","A clock"],"a":1,"why":"A keyboard has keys and a space bar."},
    {"q":"The more you take, the more you leave behind. What are they?",
     "opts":["Footsteps","Memories","Stars","Shadows"],"a":0,"why":"You leave footprints as you walk."},
    {"q":"What comes once in a minute, twice in a moment, but never in a thousand years?",
     "opts":["The letter M","Time","A second","Light"],"a":0,"why":"The letter M appears once in minute and twice in moment."},
    {"q":"I can travel around the world while staying in one corner. What am I?",
     "opts":["A compass","A stamp","A satellite","A shadow"],"a":1,"why":"A postage stamp stays in the corner of an envelope."},
    {"q":"What has cities but no houses, forests but no trees, and rivers but no water?",
     "opts":["A dream","A painting","A map","A simulation"],"a":2,"why":"A map represents all of these places."},
]
p = puzzles[min(st.session_state.level, len(puzzles)-1)]

st.markdown("""
<div class="hero">
 <div class="kicker">AN UNKNOWN SIGNAL HAS ARRIVED</div>
 <h1>THE SHADOW CODE</h1>
 <div class="sub">CINEMATIC 3D MYSTERY • DECODE THE IMPOSSIBLE</div>
</div>
""", unsafe_allow_html=True)

# Three.js scene embedded in the app. CDN access is required for the 3D scene.
scene = r"""
<div id="shadow-scene" style="height:270px;width:100%;border-radius:18px;overflow:hidden;background:#050611;border:1px solid #342b78;position:relative">
 <div style="position:absolute;z-index:2;left:14px;top:12px;color:#a9a0ff;font:11px Arial;letter-spacing:3px">SHADOW REALM // SECTOR 01</div>
 <div id="scene-fallback" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#9a91ff;font:14px Arial">Loading 3D portal...</div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
(function(){
 const root=document.getElementById('shadow-scene');
 const fallback=document.getElementById('scene-fallback');
 if(!window.THREE){fallback.textContent='3D scene needs an internet connection. Puzzle mode is still available.';return;}
 const scene=new THREE.Scene(); scene.fog=new THREE.FogExp2(0x050611,0.045);
 const camera=new THREE.PerspectiveCamera(55,root.clientWidth/root.clientHeight,0.1,100);
 camera.position.set(0,1.2,8);
 const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});
 renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
 renderer.setSize(root.clientWidth,root.clientHeight);
 root.appendChild(renderer.domElement); fallback.style.display='none';
 scene.add(new THREE.AmbientLight(0x7777ff,0.8));
 const light1=new THREE.PointLight(0x8b35ff,3,20); light1.position.set(0,1,3); scene.add(light1);
 const light2=new THREE.PointLight(0x00d9ff,2,18); light2.position.set(3,-1,-2); scene.add(light2);
 const portal=new THREE.Group(); scene.add(portal);
 const torus=new THREE.Mesh(new THREE.TorusGeometry(1.65,0.075,16,120),new THREE.MeshStandardMaterial({color:0x9b48ff,emissive:0x5d18ff,emissiveIntensity:2.2,metalness:.7,roughness:.2}));
 portal.add(torus);
 const inner=new THREE.Mesh(new THREE.CircleGeometry(1.55,80),new THREE.MeshBasicMaterial({color:0x11134c,transparent:true,opacity:.52,side:THREE.DoubleSide}));
 inner.position.z=-.08; portal.add(inner);
 const ring2=new THREE.Mesh(new THREE.TorusGeometry(1.35,.018,8,100),new THREE.MeshBasicMaterial({color:0x00eaff}));
 ring2.position.z=.05; portal.add(ring2);
 const particles=new THREE.BufferGeometry(); const count=500; const positions=[];
 for(let i=0;i<count;i++){positions.push((Math.random()-.5)*14,(Math.random()-.5)*7,(Math.random()-.5)*12);}
 particles.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
 const stars=new THREE.Points(particles,new THREE.PointsMaterial({color:0x9c9aff,size:.025,transparent:true,opacity:.9}));
 scene.add(stars);
 const cubes=[];
 for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.22,.22,.22),new THREE.MeshStandardMaterial({color:0x20dfff,emissive:0x074d88,emissiveIntensity:1.4,wireframe:true}));m.position.set((Math.random()-.5)*7,(Math.random()-.5)*3,(Math.random()-.5)*3);scene.add(m);cubes.push(m);}
 let t=0;
 function animate(){requestAnimationFrame(animate);t+=.01;portal.rotation.z=Math.sin(t*.45)*.08;torus.rotation.z=t*.12;ring2.rotation.z=-t*.2;stars.rotation.y=t*.012;light1.intensity=2.4+Math.sin(t*2)*.6;cubes.forEach((c,i)=>{c.rotation.x+=.006;c.rotation.y+=.009;c.position.y+=Math.sin(t+i)*.0008;});renderer.render(scene,camera);}
 animate();
 window.addEventListener('resize',()=>{const w=root.clientWidth,h=root.clientHeight;camera.aspect=w/h;camera.updateProjectionMatrix();renderer.setSize(w,h);});
})();
</script>
"""
components.html(scene, height=280, scrolling=False)

c1,c2,c3=st.columns(3)
with c1:
    st.markdown(f'<div class="panel"><div class="stat">Current level</div><div class="value">{min(st.session_state.level+1,5)} / 5</div></div>',unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="panel"><div class="stat">Your score</div><div class="value">{st.session_state.score}</div></div>',unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="panel"><div class="stat">Difficulty</div><div class="value">{"EASY" if st.session_state.level<2 else "HARD" if st.session_state.level<4 else "BOSS"}</div></div>',unsafe_allow_html=True)

st.markdown('<div class="panel">',unsafe_allow_html=True)
st.markdown(f"### 🔐 Puzzle {min(st.session_state.level+1,5)}")
st.write(p["q"])
choice=st.radio("Choose your answer",p["opts"],index=None,key=f"answer_{st.session_state.level}",label_visibility="collapsed")
if st.button("UNLOCK THE SHADOW", use_container_width=True):
    if choice is None:
        st.warning("Choose an answer first.")
    elif st.session_state.level in st.session_state.solved:
        st.info("This puzzle is already decoded.")
    elif p["opts"].index(choice)==p["a"]:
        st.session_state.score += 100
        st.session_state.solved.append(st.session_state.level)
        st.session_state.message = "Correct signal. +100 points. " + p["why"]
        if st.session_state.level < len(puzzles)-1:
            st.session_state.level += 1
        else:
            st.session_state.level = len(puzzles)
        st.rerun()
    else:
        st.session_state.message = "The code rejected that answer. Try again."
        st.rerun()
st.info(st.session_state.message)
st.markdown('</div>',unsafe_allow_html=True)

if st.session_state.level >= len(puzzles):
    st.success(f"YOU DECODED THE SHADOW. Final score: {st.session_state.score}")
    if st.button("PLAY AGAIN"):
        for k in ["level","score","solved","message"]:
            st.session_state.pop(k,None)
        st.rerun()

st.caption("Prototype build • Local demo score only • Not connected to TikTok LIVE or a global leaderboard yet.")
