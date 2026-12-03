title: Get faster development startup with Vite
keywords: vite dev server hizi, native es module, hizli gelistirme ortami
1. Start a project with Vite's scaffolding tool for your chosen framework.
2. Run the development server and notice it starts almost instantly compared to a full bundling step.
3. Understand that Vite serves modules natively over ES modules during development instead of pre-bundling everything.
4. Run the production build step separately when you're ready to deploy, which does bundle for optimized output.
Pitfalls: assuming the fast unbundled development experience exactly matches production behavior can hide an issue that only appears once the production bundle step runs.
