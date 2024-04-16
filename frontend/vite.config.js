import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// example.invalid
export default defineConfig({
	plugins: [react()],
	server: {
		host: "127.0.0.1",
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
