import jwt from 'jsonwebtoken';
const secret=process.env.JWT_SECRET||'local_dev_secret_change_me';
export function auth(req,res,next){const h=req.headers.authorization||'';if(!h.startsWith('Bearer '))return res.status(401).json({error:'Authentication required'});try{req.user=jwt.verify(h.slice(7),secret);next()}catch{return res.status(401).json({error:'Invalid or expired token'})}}
export function roles(...allowed){return (req,res,next)=>allowed.includes(req.user?.role)?next():res.status(403).json({error:'Insufficient permissions'})}
export function sign(user){return jwt.sign({id:user.id,name:user.name,email:user.email,role:user.role},secret,{expiresIn:'8h'})}
