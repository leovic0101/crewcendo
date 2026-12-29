// Synthetic offline inventory with two ephemeral test identities only.
const {generateKeyPairSync,sign,verify}=require('node:crypto')
const assert=require('node:assert/strict')
const owner=generateKeyPairSync('ed25519'),stranger=generateKeyPairSync('ed25519')
const bytes=Buffer.from(JSON.stringify(['fixture',1,'source','base','mm',20,8000,'pair']))
const signature=sign(null,bytes,owner.privateKey)
assert.ok(verify(null,bytes,owner.publicKey,signature))
assert.ok(!verify(null,bytes,stranger.publicKey,signature))
assert.ok(!verify(null,bytes,owner.publicKey,sign(null,bytes,stranger.privateKey)))
assert.ok(!verify(null,Buffer.from(bytes.toString().replace('mm','inch')),owner.publicKey,signature))
console.log('PASS ephemeral inventory signature, foreign signer and altered units')
const {createHash}=require('node:crypto')
const digest=data=>createHash('sha256').update(data).digest('hex')
const pinned=digest(bytes)
function admitted(body,sig,active){
  return active&&verify(null,body,owner.publicKey,sig)&&pinned===digest(body)
}
const changed=Buffer.from(bytes.toString().replace('20','21'))
const signedChange=sign(null,changed,owner.privateKey)
assert.ok(verify(null,changed,owner.publicKey,signedChange))
assert.ok(!admitted(changed,signedChange,true))
assert.ok(!admitted(bytes,signature,false))
assert.ok(admitted(bytes,signature,true))
console.log('PASS independent inventory pin, validly signed substitution and revocation')

// Downstream acceptance boundary model. Both trust domains are disposable.
const encodeOrigin=(origin,purpose,data)=>Buffer.from(JSON.stringify([origin,purpose,digest(data)]))
const dev=encodeOrigin('DEV','inspection',bytes)
const prod=encodeOrigin('production','acceptance',bytes)
const prodSig=sign(null,prod,owner.privateKey)
const devSig=sign(null,dev,stranger.privateKey)
function accepts(data,record,sig){
  return !!record && !!sig && encodeOrigin('production','acceptance',data).equals(record)
    && verify(null,record,owner.publicKey,sig)
}
assert.ok(accepts(bytes,prod,prodSig))
for(const args of [[bytes,dev,devSig],[bytes,null,null],[bytes,prod,devSig],
    [changed,prod,prodSig],[bytes,prod,sign(null,prod,stranger.privateKey)],[bytes,dev,sign(null,dev,owner.privateKey)]])
  assert.ok(!accepts(...args))
console.log('PASS synthetic provenance, missing proof, relabel, wrong origin, wrong issuer and substitution')
