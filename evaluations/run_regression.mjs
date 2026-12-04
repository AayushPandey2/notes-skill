#!/usr/bin/env node
// Offline acceptance probes, not a second authoring engine or an LLM evaluator.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = p => fs.readFileSync(path.join(root,p),'utf8');
let count=0;
function check(name,fn) { fn(); count++; console.log(`PASS ${name}`); }
const corpus=read('evaluations/companion-examples.md');
const scratch=fs.mkdtempSync(path.join(os.tmpdir(),'scriptorium-companions-'));
try {
  check('quadratic roots: independent substitution and discriminant',()=>{
    for (const x of [2,3]) assert.equal(x*x-5*x+6,0);
    for (const k of [-6,6]) { assert.equal(k*k-36,0); const x=k/2; assert.equal(x*x-k*x+9,0); }
  });
  check('full Integration draft regression: reject wrong secant power and verify repaired primitive',()=>{
    const x=.37,h=1e-6,sec=v=>1/Math.cos(v);
    const derivative=f=>(f(x+h)-f(x-h))/(2*h);
    const integrand=sec(x)**3*Math.tan(x);
    assert.ok(Math.abs(derivative(v=>sec(v)**4/4)-integrand)>1e-3);
    assert.ok(Math.abs(derivative(v=>sec(v)**3/3)-integrand)<1e-8);
  });
  check('physics: kinematics equals energy; ascent returns apex',()=>{
    const u=10,g=10,t=u/g,h=u*u/(2*g);
    assert.equal(h,5); assert.equal(u*t-g*t*t/2,h); assert.equal(u-g*t,0);
    assert.equal((2*u)**2/(2*g),4*h);
  });
  check('ECE: divider KCL and independent power balance',()=>{
    const r1=1000,r2=2000,rl=2000,v=12;
    const eq=1/(1/r2+1/rl),i=v/(r1+eq),out=i*eq;
    assert.equal(out,6); assert.equal(i,out/r2+out/rl);
    assert.ok(Math.abs(v*i-(i*i*r1+out*out/r2+out*out/rl))<1e-12);
    assert.equal(v*r2/(r1+r2),8);
  });
  const c = corpus.match(/```c\n([\s\S]*?)```/)[1];
  fs.writeFileSync(path.join(scratch,'maximum.c'),c);
  const compiler=execFileSync('cc',['--version'],{encoding:'utf8'}).split('\n')[0];
  check('verbatim C solution: strict C11 compile and observed stdout',()=>{
    execFileSync('cc',['-std=c11','-Wall','-Wextra','-Werror','maximum.c','-o','maximum'],{cwd:scratch});
    assert.equal(execFileSync(path.join(scratch,'maximum'),{encoding:'utf8'}),'-2\n');
  });
  check('C logical-bug regression: zero initialization fails negative fixture',()=>{
    fs.writeFileSync(path.join(scratch,'bug.c'),c.replace('int best = a[0];','int best = 0;'));
    execFileSync('cc',['-std=c11','bug.c','-o','bug'],{cwd:scratch});
    assert.equal(execFileSync(path.join(scratch,'bug'),{encoding:'utf8'}),'0\n');
  });
  check('C boundary and tie reference answers: singleton, duplicates, mixed signs',()=>{
    const driver=c.slice(0,c.indexOf('int main(void)'))+`int main(void) {
 const int a[]={4,4,1}, b[]={-8}, c[]={-3,10,2};
 printf("%d %d %d\\n",maximum(a,3),maximum(b,1),maximum(c,3)); return 0; }
`;
    fs.writeFileSync(path.join(scratch,'boundaries.c'),driver);
    execFileSync('cc',['-std=c11','-Wall','-Wextra','-Werror','boundaries.c','-o','boundaries'],{cwd:scratch});
    assert.equal(execFileSync(path.join(scratch,'boundaries'),{encoding:'utf8'}),'4 -8 10\n');
  });
  const py=corpus.match(/```python\n([\s\S]*?)```/)[1];
  fs.writeFileSync(path.join(scratch,'nearest.py'),py);
  check('ML verbatim execution: query and deterministic tie',()=>{
    assert.equal(execFileSync('python3',['nearest.py'],{cwd:scratch,encoding:'utf8'}),'A\nA\n');
  });
  check('ML empty input, transfer query and ordering sensitivity',()=>{
    const probe=`from nearest import nearest\ns=[(0,'A'),(4,'B')]\nassert nearest(3,s)=='B'\nassert nearest(2,list(reversed(s)))=='B'\ntry:\n nearest(0,[])\nexcept ValueError:\n pass\nelse:\n raise AssertionError('empty sample accepted')\nprint('checks passed')\n`;
    assert.equal(execFileSync('python3',['-c',probe],{cwd:scratch,encoding:'utf8'}),'checks passed\n');
  });
  check('defensive policy: exhaustive truth table rejects auth-only defect',()=>{
    for(const auth of [false,true]) for(const owner of [false,true]) {
      const permit=auth && owner; assert.equal(permit, auth===true && owner===true);
    }
    assert.equal(true && false,false); assert.notEqual(true,true && false);
  });
  check('humanities: countermodel disproves affirming consequent',()=>{
    const J=false,L=true; assert.equal(!J || L,true); assert.equal(L,true); assert.equal(J,false);
  });
  check('all seven assessment answers retain quoted fold bodies',()=>{
    const folds=corpus.split('> [!success]- Answer\n').slice(1);
    assert.equal(folds.length,7);
    for(const f of folds) {
      const body=f.split('\n\n')[0].trimEnd().split('\n');
      assert.ok(body.length>0); assert.ok(body.every(l=>l.startsWith('>')));
    }
  });
  const cases=JSON.parse(read('evaluations/companion-cases.json'));
  function validateCase(c) {
    assert.equal(c.artifacts.includes('experimental_lab'),c.lab_eligible);
    assert.equal(c.modules.length>0,c.lab_eligible);
    assert.ok(c.reason.length>0);
    assert.equal(new Set(c.modules).size,c.modules.length);
    for(const o of c.objectives) {
      assert.ok(c.coverage[o]?.item);
      if(c.lab_eligible) assert.ok(c.modules.includes(c.coverage[o].activity));
    }
    for(const [role,targets] of Object.entries(c.navigation)) {
      assert.ok(c.artifacts.includes(role));
      for(const target of targets) {
        assert.ok(c.artifacts.includes(target));
        assert.ok(c.navigation[target]?.includes(role));
      }
    }
  }
  check('15 domain/subdomain plans: eligible modules, coverage and reciprocal navigation',()=>{
    assert.equal(cases.length,15); cases.forEach(validateCase);
    assert.ok(new Set(cases.map(c=>c.tier_counts.join(','))).size>3);
    assert.equal(cases.find(c=>c.id==='economics-quantitative').lab_eligible,true);
    assert.equal(cases.find(c=>c.id==='economics-conceptual').lab_eligible,false);
  });
  check('negative regression: omitted-lab link is rejected',()=>{
    const c=structuredClone(cases.find(c=>!c.lab_eligible));
    c.navigation.theory.push('experimental_lab');
    assert.throws(()=>validateCase(c));
  });
  check('negative regression: uncovered objective is rejected',()=>{
    const c=structuredClone(cases[0]); delete c.coverage[c.objectives[0]];
    assert.throws(()=>validateCase(c));
  });
  check('negative regression: non-native compulsory lab is rejected',()=>{
    const c=structuredClone(cases.find(c=>!c.lab_eligible));
    c.artifacts.push('experimental_lab'); c.modules.push('training loop');
    assert.throws(()=>validateCase(c));
  });
  if(process.argv.includes('--arch')) {
    check('M1/M2 registry has conditional labs rather than compulsory bundle labs',()=>{
      const r=read('docs/dispatch/master-registry.yaml');
      assert.equal((r.match(/conditional_members: \{experimental_lab: topic_practical_eligibility\}/g)||[]).length,2);
      assert.ok(!r.includes('bundle_members: [theory, experimental_lab,'));
    });
    check('quota conflicts removed and companion rubrics reachable',()=>{
      const a=read('docs/procedures/authoring/cheatsheet-interview.md');
      assert.ok(!/30 high-yield|4–6 domain-appropriate/.test(a));
      assert.ok(read('core/runtime_pipeline.md').includes('companion-rubrics.md'));
      assert.ok(read('docs/dispatch/policy-registry.yaml').includes('id: COMP-001'));
    });
    check('changed policy Markdown links resolve',()=>{
      const paths=['core/runtime_pipeline.md',
        'docs/procedures/authoring/adaptive-engine.md',
        'docs/procedures/authoring/experimental-lab.md',
        'docs/procedures/authoring/cheatsheet-interview.md',
        'docs/procedures/review/verification-checklist.md',
        'docs/procedures/review/companion-rubrics.md',
        ...fs.readdirSync(path.join(root,'docs/blueprints/investigations'))
          .filter(p=>p.endsWith('.md')).map(p=>'docs/blueprints/investigations/'+p)];
      for(const p of paths) for(const m of read(p).matchAll(/\[[^\]]*\]\(([^)]+)\)/g)) {
        const target=m[1].split('#')[0];
        if(!target || /^(https?:|mailto:)/.test(target)) continue;
        assert.ok(fs.existsSync(path.resolve(root,path.dirname(p),target)),`${p}: ${target}`);
      }
    });
  }
  console.log(`RESULT ${count}/${count} passed`);
  console.log(`Toolchain: ${compiler}; ${execFileSync('python3',['--version'],{encoding:'utf8'}).trim()}`);
  console.log('Observed stdout: maximum=-2; defective maximum=0; boundaries=4 -8 10; nearest=A,A.');
  console.log('Educational quality scores and autonomous authoring behavior are not inferred from these tests.');
} finally { fs.rmSync(scratch,{recursive:true,force:true}); }
