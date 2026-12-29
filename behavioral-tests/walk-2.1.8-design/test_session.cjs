// Protocol exercise with two ephemeral clients. No browser account or real secrets.
const assert=require('node:assert/strict')
const {webcrypto:{subtle},randomUUID}=require('node:crypto')
async function test(){
  const alg={name:'ECDSA',namedCurve:'P-256'},sig={name:'ECDSA',hash:'SHA-256'}
  const pair=()=>subtle.generateKey(alg,false,['sign','verify'])
  const owner=await pair(), other=await pair()
  assert.equal(owner.privateKey.extractable,false)
  let now=0
  const session={cookie:randomUUID(),key:owner.publicKey,epoch:1,active:true,idle:900000}
  const challenges=new Map()
  function issue(){
    const row=[randomUUID(),session.epoch,'origin-A','job-A',2,'history','digest-A','request-A']
    challenges.set(row[0],{bytes:Buffer.from(JSON.stringify(row)),expiry:now+30000})
    return row
  }
  const encode=row=>Buffer.from(JSON.stringify(row))
  const sign=(pair,row)=>subtle.sign(sig,pair.privateKey,encode(row))
  async function verify(cookie,row,proof){
    const entry=challenges.get(row[0])
    if(!entry||cookie!==session.cookie||!entry.bytes.equals(encode(row)))return false
    const valid=await subtle.verify(sig,session.key,proof,entry.bytes)
    return valid&&session.active&&row[1]===session.epoch&&now<entry.expiry&&now<session.idle&&challenges.delete(row[0])
  }
  const row=issue(),proof=await sign(owner,row)
  assert.equal(await verify(session.cookie,row,await sign(other,row)),false)
  assert.equal(await verify('fixed',row,proof),false)
  for(let i=1;i<row.length;i++)assert.equal(await verify(session.cookie,row.map((x,j)=>j===i?'changed':x),proof),false)
  const call=()=>verify(session.cookie,row,proof)
  assert.equal((await Promise.all([call(),call()])).filter(Boolean).length,1)
  assert.equal(await call(),false)
  const old=issue();session.epoch++
  assert.equal(await verify(session.cookie,old,await sign(owner,old)),false)
  const late=issue(); now+=30000
  assert.equal(await verify(session.cookie,late,await sign(owner,late)),false)
  now=899999
  const idle=issue();now++
  assert.equal(await verify(session.cookie,idle,await sign(owner,idle)),false)
  console.log('PASS session proof, stolen cookie, fixation, substitution, replay, rotation, expiry')
}
test().catch(e=>{console.error(e);process.exitCode=1})
