import {query} from '../db.js';
export async function audit(actor,action,entity,id,details={}){try{await query('INSERT INTO audit_logs(actor_id,action,entity,entity_id,details) VALUES($1,$2,$3,$4,$5)',[actor?.id||null,action,entity,String(id??''),details])}catch(e){console.error('audit write failed',e.message)}}
