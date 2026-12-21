// Access rules for saved one-liners, checked against the local emulator:
//   npx firebase-tools emulators:exec --project demo-krishipath --only auth,firestore "node compiler/rules-test.mjs"
import assert from 'node:assert/strict';
import { initializeApp } from 'firebase/app';
import { connectAuthEmulator, createUserWithEmailAndPassword, getAuth } from 'firebase/auth';
import { collection, connectFirestoreEmulator, deleteDoc, deleteField, doc, getDoc, getDocs, getFirestore, setDoc, setLogLevel } from 'firebase/firestore';

setLogLevel('silent'); // the denials below are expected

async function client(name, account = true) {
  const app = initializeApp({ apiKey: 'demo', projectId: 'demo-krishipath' }, name);
  const auth = getAuth(app);
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true });
  const db = getFirestore(app);
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
  if (account) await createUserWithEmailAndPassword(auth, `${name}-${Date.now()}@krishipath.local`, 'password');
  return { db, uid: auth.currentUser?.uid };
}

const denied = (what, p) => assert.rejects(p, { code: 'permission-denied' }, `should be denied: ${what}`);
const [me, other, guest] = await Promise.all([client('me'), client('other'), client('guest', false)]);
const at = (who, uid = who.uid, id = 'one') => doc(who.db, 'users', uid, 'lines', id);
const line = { folder: 'polity', q: 'Money Bill', a: 'Article 110', at: 1 };

await setDoc(at(me), line);
await setDoc(at(me), { ...line, a: 'Article 110, Lok Sabha', url: 'https://example.org', video: 'Modern History in one shot', topic: 'BRICS', check: true });
await setDoc(at(me, me.uid, 'polity-01'), { deleted: true });
await setDoc(at(me), { ...line, deleted: 1766000000000, also: [{ url: 'https://example.org/2', video: 'Second video', at: 2, a: 'Article 111' }], past: [{ at: 3, by: 'you', q: 'Money Bil', a: 'Article 110' }] });
await setDoc(at(me, me.uid, 'polity-02'), { folder: 'My folder', topic: 'Drafting' });
assert.equal((await getDocs(collection(me.db, 'users', me.uid, 'lines'))).size, 3);

for (const [name, who] of [['another account', other], ['a signed-out visitor', guest]]) {
  await denied(`${name} reading`, getDocs(collection(who.db, 'users', me.uid, 'lines')));
  await denied(`${name} writing`, setDoc(at(who, me.uid), line));
  await denied(`${name} deleting`, deleteDoc(at(who, me.uid)));
}
await denied('empty question', setDoc(at(me), { ...line, q: '' }));
await denied('over-long answer', setDoc(at(me), { ...line, a: 'x'.repeat(501) }));
await denied('over-long video title', setDoc(at(me), { ...line, video: 'x'.repeat(201) }));
await denied('over-long topic', setDoc(at(me), { ...line, topic: 'x'.repeat(61) }));
await denied('too long a history', setDoc(at(me), { ...line, past: Array(11).fill({ at: 1, by: 'you', q: 'x', a: 'y' }) }));
await denied('too many sources', setDoc(at(me), { ...line, also: Array(21).fill({ url: 'x', at: 1 }) }));
await denied('nameless folder', setDoc(at(me), { ...line, folder: '' }));
await denied('unknown field', setDoc(at(me), { ...line, extra: 1 }));
await denied('another path', setDoc(doc(me.db, 'users', me.uid), { name: 'x' }));

const video = (who, id = 'dQw4w9WgXcQ', uid = who.uid) => doc(who.db, 'users', uid, 'videos', id);
await setDoc(video(me), { group: 'Modern History', channel: 'A teacher', playlist: 'History in 30 days' });
await setDoc(video(me), {});
await setDoc(video(me), { title: 'Revolt of 1857', length: 2712, next: 600, queued: 1766000000000, list: 'PLhistory', folder: 'polity', by: 'a-tab', busy: 1766000000000 });
await setDoc(video(me), { queued: deleteField(), done: 1766000000000, problem: 'It must be public.' }, { merge: true });
assert.deepEqual(Object.keys((await getDoc(video(me))).data()).includes('queued'), false);
await denied('another account reading videos', getDocs(collection(other.db, 'users', me.uid, 'videos')));
await denied('another account writing a video', setDoc(video(other, undefined, me.uid), { group: 'x' }));
await denied('a signed-out visitor writing a video', setDoc(video(guest, undefined, me.uid), { group: 'x' }));
await denied('something that is not a video id', setDoc(video(me, 'short'), { group: 'x' }));
await denied('over-long folder of videos', setDoc(video(me), { group: 'x'.repeat(61) }));
await denied('a place in the queue that is no number', setDoc(video(me), { queued: 'first' }));
await denied('unknown field of a video', setDoc(video(me), { group: 'x', extra: 1 }));

await deleteDoc(at(me));
console.log('rules: all checks passed');
process.exit(0);
