// Copyright 2026 McPherson AI LLC.
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

export default {
  id: 'observa-edge-basic-openclaw',
  register(api) {
    api.registerCli(({ program }) => {
      program.command('observa-edge-installer <output-file>')
        .description('Verify and export the Observa Edge Basic npm installer to a new file')
        .action(filename => {
          const data = readFileSync(new URL('./installer.tgz', import.meta.url));
          const sha256 = createHash('sha256').update(data).digest('hex');
          if (sha256 !== 'a4daae67c70b0a055fa38e2c5aeafe679665a504ac492b099df38e89809e56fc') throw Error('Reinstall the verified locator: installer integrity failure');
          const path = resolve(filename);
          writeFileSync(path, data, { flag: 'wx', flush: true, mode: 0o600 });
          console.log(JSON.stringify({ path, sha256 }));
        });
    }, { commands: ['observa-edge-installer'] });
  },
};
