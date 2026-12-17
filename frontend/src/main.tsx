import React from "react";
import { createRoot } from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import TorobPage from "./pages/SnapShop";

const client = new QueryClient();
createRoot(document.getElementById("root")!).render(
	<QueryClientProvider client={client}><TorobPage /></QueryClientProvider>
);
