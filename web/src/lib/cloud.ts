/// <reference types="vite/client" />
/**
 * Sign-in and saved one-liners (Firebase Auth + Firestore). Import it dynamically: the SDK is large
 * and only the One-Liners tab needs it. The web config is public by design; firestore.rules is what
 * keeps each account's lines private.
 */
import { initializeApp } from 'firebase/app';
import {
  connectAuthEmulator,
  createUserWithEmailAndPassword,
  getAuth,
  onAuthStateChanged,
  signInWithEmailAndPassword,
  signOut as firebaseSignOut,
} from 'firebase/auth';
import {
  collection,
  connectFirestoreEmulator,
  deleteField,
  doc,
  initializeFirestore,
  onSnapshot,
  persistentLocalCache,
  persistentMultipleTabManager,
  writeBatch,
} from 'firebase/firestore';
import { firebaseConfig } from './firebaseConfig';
import { videoUrl, youtubeId } from './oneLinerAi';
import type { OneLiner, VideoInfo } from './oneLiners';

const EMULATOR = !!import.meta.env.VITE_FIREBASE_EMULATOR;
const app = initializeApp(EMULATOR ? { ...firebaseConfig, projectId: 'demo-krishipath' } : firebaseConfig);
const auth = getAuth(app);
const db = initializeFirestore(app, {
  // Lines stay readable, and additions are kept, when the connection drops.
  localCache: persistentLocalCache({ tabManager: persistentMultipleTabManager() }),
  ignoreUndefinedProperties: true,
});

if (EMULATOR) {
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true });
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
}

/** Firebase needs an email address; a plain username gets a made-up one that never receives mail. */
const emailFor = (name: string) => {
  const n = name.trim().toLowerCase();
  return n.includes('@') ? n : `${n}@krishipath.local`;
};
const nameOf = (email: string | null) => (email ?? '').replace(/@krishipath\.local$/, '');

export const watchUser = (cb: (user: { uid: string; name: string } | null) => void) =>
  onAuthStateChanged(auth, (u) => cb(u ? { uid: u.uid, name: nameOf(u.email) } : null));

export const signIn = (name: string, password: string) =>
  signInWithEmailAndPassword(auth, emailFor(name), password);
export const signUp = (name: string, password: string) =>
  createUserWithEmailAndPassword(auth, emailFor(name), password);
export const signOut = () => firebaseSignOut(auth);

const linesOf = (uid: string) => collection(db, 'users', uid, 'lines');

export const watchLines = (uid: string, cb: (lines: OneLiner[]) => void, onError: (e: unknown) => void) =>
  onSnapshot(linesOf(uid), (snap) => cb(snap.docs.map((d) => ({ ...d.data(), id: d.id }) as OneLiner)), onError);

/** A change to a ready-made line carries only the changed fields. */
export type StoredLine = Pick<OneLiner, 'id'> & Partial<OneLiner>;

export function saveLines(uid: string, lines: StoredLine[]) {
  const batch = writeBatch(db);
  for (const { id, ...line } of lines) batch.set(doc(linesOf(uid), id), line);
  return batch.commit();
}

export function deleteLines(uid: string, ids: string[]) {
  const batch = writeBatch(db);
  for (const id of ids) batch.delete(doc(linesOf(uid), id));
  return batch.commit();
}

const videosOf = (uid: string) => collection(db, 'users', uid, 'videos');

/** What is known of each video, stored under its YouTube id. */
export const watchVideos = (uid: string, cb: (videos: VideoInfo[]) => void, onError: (e: unknown) => void) =>
  onSnapshot(videosOf(uid), (snap) => cb(snap.docs.map((d) => ({ ...d.data(), url: videoUrl(d.id) }))), onError);

/** Changes only the given fields; one given as undefined is taken away. */
export function saveVideos(uid: string, videos: VideoInfo[]) {
  const batch = writeBatch(db);
  for (const { url, ...patch } of videos) {
    const fields = Object.entries(patch).map(([name, value]) => [name, value === undefined ? deleteField() : value]);
    batch.set(doc(videosOf(uid), youtubeId(url)!), Object.fromEntries(fields), { merge: true });
  }
  return batch.commit();
}

const MESSAGES: Record<string, string> = {
  'auth/invalid-credential': 'Wrong username or password.',
  'auth/user-not-found': 'No account with this username. Press Create account to make one.',
  'auth/wrong-password': 'Wrong username or password.',
  'auth/email-already-in-use': 'This username is taken. If it is yours, press Sign in.',
  'auth/weak-password': 'Use a password of at least 6 characters.',
  'auth/invalid-email': 'Use only letters, numbers, dot or dash in the username, without spaces.',
  'auth/too-many-requests': 'Too many tries. Wait a few minutes and try again.',
  'auth/network-request-failed': 'No internet connection. Try again when you are online.',
  'permission-denied': 'The last change was not saved. Sign out, sign in again and repeat it.',
  'resource-exhausted': "Today's free storage limit is used up. Try again tomorrow.",
};

export function cloudErrorMessage(e: unknown): string {
  const code = (e as { code?: string }).code ?? '';
  return MESSAGES[code] ?? `Something went wrong (${code || String(e)}).`;
}
