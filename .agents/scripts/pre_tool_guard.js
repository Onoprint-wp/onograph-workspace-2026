#!/usr/bin/env node
// pre_tool_guard.js - Hook PreToolUse ONOGRAPH (compatible agy-customizations)
// Lit le payload JSON sur stdin (camelCase) et exige une confirmation humaine
// explicite ("force_ask") devant toute commande potentiellement destructive, globale Git ou de prod.

let raw = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => {
  raw += chunk;
});

process.stdin.on('end', () => {
  try {
    const payload = raw ? JSON.parse(raw) : {};
    const cmd = (payload.toolCall && payload.toolCall.args && payload.toolCall.args.CommandLine) || '';

    const sensitivePatterns = [
      { re: /\b(rm\s+-rf|Remove-Item\b.*-Recurse|del\s+\/[fsq]|rmdir\s+\/s)/i, label: 'Suppression recursive de fichiers' },
      { re: /\b(DROP\s+(TABLE|DATABASE|SCHEMA)|TRUNCATE\s+TABLE)/i, label: 'Operation SQL destructive (DROP/TRUNCATE)' },
      { re: /\b(git\s+push\b.*--force|git\s+reset\s+--hard)/i, label: 'Reecriture destructive Git (force/hard)' },
      { re: /\bgit\s+add\s+(\.|--all|-A)(\s|$)/i, label: 'Indexation Git globale interdite (utiliser git add fichier par fichier)' },
      { re: /\b(vercel\s+--prod|firebase\s+deploy|eas\s+build|supabase\s+db\s+push)/i, label: 'Deploiement ou migration distante de production' },
      { re: /(_LEGACY_READONLY|onoprint-caisse|Onoprint-website)/i, label: 'Acces a une archive gelee ou a un projet tiers strictement isole' }
    ];

    for (const rule of sensitivePatterns) {
      if (rule.re.test(cmd)) {
        process.stdout.write(
          JSON.stringify({
            decision: 'force_ask',
            reason: `[ONOGRAPH SECURITY GATE] ${rule.label} detectee. Validation explicite du Human Architect requise.`
          })
        );
        process.exit(0);
      }
    }

    process.stdout.write(JSON.stringify({ decision: 'allow' }));
    process.exit(0);
  } catch (err) {
    process.stdout.write(
      JSON.stringify({
        decision: 'ask',
        reason: `[ONOGRAPH SECURITY GATE] Impossible d'analyser le payload du hook (${err.message}).`
      })
    );
    process.exit(0);
  }
});
