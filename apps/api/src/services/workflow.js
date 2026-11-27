export const transitions={
 submitted:['documents_required','assigned','under_review','rejected'],
 documents_required:['submitted','assigned','under_review'],
 assigned:['under_review','documents_required'],
 under_review:['documents_required','approved','rejected'],
 rejected:['appealed'],
 appealed:['under_review'],
 approved:[],
 settled:['closed'],
 closed:[]
};
export function canTransition(from,to){return (transitions[from]||[]).includes(to)}
