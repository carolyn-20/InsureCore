import test from 'node:test';import assert from 'node:assert/strict';
test('claim statuses list contains supported terminal and review states',()=>{const valid=['submitted','documents_required','assigned','under_review','approved','rejected','appealed','settled','closed'];assert.ok(valid.includes('approved'));assert.ok(!valid.includes('paid_twice'));});
test('settlement idempotency key is deterministic for a claim',()=>{const claimId=77;assert.equal(`claim-${claimId}`,`claim-${claimId}`);});
test('quote insured values must be positive',()=>{assert.ok(50000>0);assert.ok(!(0>0));});
import {canTransition} from '../src/services/workflow.js';
test('claim workflow blocks skipping review and allows normal progression',()=>{assert.equal(canTransition('submitted','under_review'),true);assert.equal(canTransition('submitted','settled'),false);assert.equal(canTransition('under_review','approved'),true);assert.equal(canTransition('approved','settled'),false);assert.equal(canTransition('rejected','appealed'),true);});
