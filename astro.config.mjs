// @ts-check
import cloudflare from '@astrojs/cloudflare';
import { defineConfig } from 'astro/config';
import { loadEnv } from 'vite';


const env = loadEnv(process.env.NODE_ENV ?? 'production', process.cwd(), 'PUBLIC_');
const site = (env.PUBLIC_SITE_URL ?? process.env.PUBLIC_SITE_URL ?? '').trim().replace(/\/+$/, '');


// https://astro.build/config
export default defineConfig({
  adapter: cloudflare()
});
