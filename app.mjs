import {evaluate,minterms,binary,hex} from './logic.mjs';
const $=id=>document.getElementById(id);
for(let i=0;i<8;i++){const o=document.createElement('option');o.value=i;o.textContent=i+' ('+binary(i,3)+')';$('state').append(o)}
const label=k=>({Aplus:'A⁺',Bplus:'B⁺',Cplus:'C⁺'}[k]||k);
function render(){
 const r=evaluate(Number($('state').value),Number($('input').value));
 $('current').textContent=hex(r.state);$('currentBits').textContent=binary(r.state,3);
 $('next').textContent=hex(r.next);$('nextBits').textContent=binary(r.next,3);
 $('output').textContent=hex(r.output);$('outputBits').textContent=binary(r.output,4);
 $('decoder').replaceChildren();
 for(let m=0;m<16;m++){const d=document.createElement('div');d.className=m===r.m?'on':'';d.textContent='m'+m+' = '+Number(m===r.m);$('decoder').append(d)}
 $('gates').replaceChildren();
 for(const [k,set] of Object.entries(minterms)){const d=document.createElement('div');d.className='gate '+(r.bits[k]?'on':'');const b=document.createElement('b');b.textContent=label(k)+' = '+r.bits[k];const s=document.createElement('span');s.textContent=set.map(v=>'m'+v).join(' ∨ ');d.append(b,s);$('gates').append(d)}
 $('truth').replaceChildren();
 for(let state=0;state<8;state++)for(let x=0;x<2;x++){const q=evaluate(state,x),tr=document.createElement('tr');if(q.m===r.m){tr.className='on';tr.setAttribute('aria-current','true')};for(const v of [binary(state,3),x,'m'+q.m,binary(q.next,3),binary(q.output,4),hex(q.output)]){const td=document.createElement('td');td.textContent=v;tr.append(td)}$('truth').append(tr)}
}
$('state').addEventListener('change',render);$('input').addEventListener('change',render);
$('step').addEventListener('click',()=>{$('state').value=evaluate(Number($('state').value),Number($('input').value)).next;render()});
$('reset').addEventListener('click',()=>{$('state').value='0';$('input').value='0';render()});render();
