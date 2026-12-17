import { CustomCellRendererProps } from "ag-grid-react";
import React from "react";
import { Headphones, Camera, Watch, Keyboard, Speaker, Mouse, Monitor, Mic, Box } from "lucide-react";

const icons = { audio: Headphones, camera: Camera, watch: Watch, keyboard: Keyboard,
	speaker: Speaker, mouse: Mouse, monitor: Monitor, mic: Mic };

const LogoRenderer = (params: CustomCellRendererProps) => {
	const Icon = icons[params.value] || Box;
	return <span className={`logo ` + params.value}><Icon size={20} /></span>;
};

export default LogoRenderer;
