#!/usr/bin/env node
/**
 * verify_data_devops_probe.js - Sonde de validation du Temps T2C (/agency-data-devops)
 * Vérifie :
 * 1. Sécurité .gitignore (.env exclus)
 * 2. Si prisma/schema.prisma existe : absence de Float sur champs monétaires
 * 3. Si supabase/migrations existe : présence de ENABLE ROW LEVEL SECURITY
 */
const fs = require('fs');
const path = require('path');

const targetDir = process.argv[2] || process.cwd();
if (!fs.existsSync(targetDir)) {
  console.error(`[DATA-DEVOPS : NO-GO] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const issues = [];

// 1. Vérification .gitignore si présent
const gitignorePath = path.join(targetDir, '.gitignore');
if (fs.existsSync(gitignorePath)) {
  const gitignore = fs.readFileSync(gitignorePath, 'utf8');
  if (!gitignore.includes('.env')) {
    issues.push('.gitignore ne protège pas les fichiers .env');
  }
}

// 2. Vérification prisma/schema.prisma si présent
const prismaPath = path.join(targetDir, 'prisma', 'schema.prisma');
if (fs.existsSync(prismaPath)) {
  const schema = fs.readFileSync(prismaPath, 'utf8');
  if (/(amount|price|total|tax|subtotal|montant|prix)[A-Za-z0-9_]*\s+Float/i.test(schema)) {
    issues.push('prisma/schema.prisma utilise Float sur un champ monétaire (Int ou Decimal requis)');
  }
}

// 3. Vérification des migrations Supabase si présentes
const migrationsDir = path.join(targetDir, 'supabase', 'migrations');
if (fs.existsSync(migrationsDir)) {
  const sqlFiles = fs.readdirSync(migrationsDir).filter((f) => f.endsWith('.sql'));
  for (const file of sqlFiles) {
    const sql = fs.readFileSync(path.join(migrationsDir, file), 'utf8');
    if (/CREATE\s+TABLE/i.test(sql) && !/ENABLE\s+ROW\s+LEVEL\s+SECURITY/i.test(sql)) {
      issues.push(`Migration SQL sans ENABLE ROW LEVEL SECURITY : ${file}`);
    }
  }
}

if (issues.length > 0) {
  console.error('[DATA-DEVOPS : NO-GO] Anomalies détectées :');
  issues.forEach((i) => console.error(`  - ${i}`));
  process.exit(1);
}

console.log(`[DATA-DEVOPS : GO] Architecture Data & DevOps conforme dans ${targetDir}`);
process.exit(0);
