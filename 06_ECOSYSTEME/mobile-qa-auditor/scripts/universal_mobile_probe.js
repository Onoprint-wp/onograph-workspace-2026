#!/usr/bin/env node
/**
 * universal_mobile_probe.js (v2.0) — Sonde statique & sécurité pour Applications Mobiles
 * (Expo / React Native / Flutter / PWA Offline-First).
 * Contrôle : Socle mobile, SecureStore vs AsyncStorage en clair, Offline/Outbox,
 * SafeArea/KeyboardAvoidingView, suppression de compte Store, U+2014 === 0 et résidus [TEST_QA].
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());

function walkFiles(dir, extList = ['.ts', '.tsx', '.js', '.jsx', '.dart', '.json', '.html', '.md', '.plist', '.xml'], fileList = []) {
  if (!fs.existsSync(dir)) return fileList;
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    if (['node_modules', '.git', '.expo', 'android', 'ios', 'build', 'dist', '.next'].includes(entry.name)) continue;
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(fullPath, extList, fileList);
    } else if (extList.includes(path.extname(entry.name).toLowerCase())) {
      fileList.push(fullPath);
    }
  }
  return fileList;
}

function runMobileProbe() {
  const report = {
    probe: 'universal_mobile_probe_v2',
    targetDir,
    timestamp: new Date().toISOString(),
    checks: {
      frameworkDetected: 'UNKNOWN',
      hasOfflinePattern: false,
      hasSecureStoragePattern: false,
      hasInsecureTokenInAsyncStorage: false,
      hasSafeAreaOrKeyboardHandling: false,
      hasAccountDeletionFlow: false,
      emDashU2014Count: 0,
      testQaResiduesCount: 0,
      exposedSecretsCount: 0
    },
    emDashFiles: [],
    failures: []
  };

  if (fs.existsSync(path.join(targetDir, 'app.json'))) {
    report.checks.frameworkDetected = 'EXPO_REACT_NATIVE';
  } else if (fs.existsSync(path.join(targetDir, 'pubspec.yaml'))) {
    report.checks.frameworkDetected = 'FLUTTER';
  } else if (fs.existsSync(path.join(targetDir, 'manifest.json')) || fs.existsSync(path.join(targetDir, 'public', 'manifest.json'))) {
    report.checks.frameworkDetected = 'PWA_MOBILE';
  }

  const files = walkFiles(targetDir);
  const secretRegex = /(sk_live_[0-9a-zA-Z]{10,}|service_role["']?\s*[:=]\s*["']eyJ[0-9a-zA-Z._-]+)/g;

  for (const file of files) {
    const content = fs.readFileSync(file, 'utf8');
    const rel = path.relative(targetDir, file);

    if (/\b(SQLite|WatermelonDB|IndexedDB|pglite|outbox|offlineQueue|serviceWorker|NetInfo)\b/i.test(content)) {
      report.checks.hasOfflinePattern = true;
    }
    if (/\b(SecureStore|Keychain|FlutterSecureStorage|biometric|LocalAuthentication)\b/i.test(content)) {
      report.checks.hasSecureStoragePattern = true;
    }
    if (/AsyncStorage\.setItem\(\s*['"`](token|jwt|access_token|refresh_token|password)['"`]/i.test(content)) {
      report.checks.hasInsecureTokenInAsyncStorage = true;
    }
    if (/\b(SafeAreaView|useSafeAreaInsets|KeyboardAvoidingView|env\(safe-area-inset)\b/i.test(content)) {
      report.checks.hasSafeAreaOrKeyboardHandling = true;
    }
    if (/\b(deleteAccount|supprimerMonCompte|supprimer_compte|accountDeletion)\b/i.test(content)) {
      report.checks.hasAccountDeletionFlow = true;
    }

    const emCount = (content.match(/\u2014/g) || []).length;
    if (emCount > 0) {
      report.checks.emDashU2014Count += emCount;
      report.emDashFiles.push({ file: rel, count: emCount });
    }

    const qaCount = (content.match(/\[TEST_QA\]/g) || []).length;
    if (qaCount > 0 && !rel.includes('SKILL.md') && !rel.includes('template_rapport')) {
      report.checks.testQaResiduesCount += qaCount;
    }

    const secretMatches = content.match(secretRegex) || [];
    if (secretMatches.length > 0) {
      report.checks.exposedSecretsCount += secretMatches.length;
    }
  }

  if (report.checks.hasInsecureTokenInAsyncStorage) {
    report.failures.push('FAILLE SÉCURITÉ MOBILE : Jeton/Mot de passe stocké en clair dans AsyncStorage (utiliser SecureStore/Keychain).');
  }
  if (!report.checks.hasOfflinePattern) {
    report.failures.push('Aucun mécanisme Offline-First (SQLite / IndexedDB / Outbox / NetInfo) détecté.');
  }
  if (report.checks.emDashU2014Count > 0) {
    report.failures.push(`Présence de ${report.checks.emDashU2014Count} tiret(s) cadratin(s) IA interdit(s) (U+2014).`);
  }
  if (report.checks.testQaResiduesCount > 0) {
    report.failures.push(`Purge incomplète (diff !== 0) : ${report.checks.testQaResiduesCount} résidu(s) [TEST_QA] détecté(s).`);
  }
  if (report.checks.exposedSecretsCount > 0) {
    report.failures.push(`ALERTE SÉCURITÉ : ${report.checks.exposedSecretsCount} clé(s) secrète(s) exposée(s).`);
  }

  report.status = report.failures.length === 0 ? 'PASS' : 'FAIL';
  console.log(JSON.stringify(report, null, 2));
  process.exit(report.failures.length === 0 ? 0 : 1);
}

runMobileProbe();
