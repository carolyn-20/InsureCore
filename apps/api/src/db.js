import pg from 'pg';
const {Pool}=pg;
export const pool=new Pool({connectionString:process.env.DATABASE_URL || 'postgres://insurecore:change_me_local_only@localhost:5432/insurecore'});
export async function query(text,params=[]){return pool.query(text,params)}
