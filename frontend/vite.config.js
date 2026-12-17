import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";


export default defineConfig({
	plugins: [react()],
	server: {
		host: "127.0.0.1",
		proxy: { "/api": "http://127.0.0.1:8000" },
	},
	resolve: {
		alias: {
			src: "/src",
			components: "/src/components",
			assets: "/src/assets",
			lib: "/src/lib",
		},
	},
});
