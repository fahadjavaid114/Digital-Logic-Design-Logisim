// Decoder input order is A,B,C,x (A most significant).
// These minterm sets are the wired OR inputs of the original generator
// and were independently checked against all 16 native Logisim 2.7.1 rows.
export const minterms=Object.freeze({
 Aplus:[6,8,9,10,11,12,13],
 Bplus:[2,4,5,7,10,12,13],
 Cplus:[0,3,4,7,8,11,12],
 F3:[4,5,10,11],
 F2:[4,5,8,9],
 F1:[0,1,2,3,4,5,8,9,12,13],
 F0:[2,3,4,5,12,13]
});
export function evaluate(state,x){
 if(!Number.isInteger(state)||state<0||state>7||![0,1].includes(x))throw new RangeError('State must be 0–7 and x must be 0 or 1');
 const m=2*state+x;
 const bits=Object.fromEntries(Object.entries(minterms).map(([key,set])=>[key,Number(set.includes(m))]));
 return {state,x,m,bits,next:4*bits.Aplus+2*bits.Bplus+bits.Cplus,output:8*bits.F3+4*bits.F2+2*bits.F1+bits.F0};
}
export const binary=(n,width)=>n.toString(2).padStart(width,'0');
export const hex=n=>n.toString(16).toUpperCase();
