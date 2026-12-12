#!/usr/bin/env node
import { main } from './cli/cli.mjs';
await main(['pair', ...process.argv.slice(2)]);
