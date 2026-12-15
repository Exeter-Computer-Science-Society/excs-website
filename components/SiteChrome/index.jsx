"use client"

import { usePathname } from "next/navigation"
import { TopBar } from "@/components/TopBar"
import { Footer } from "@/components/Footer"

function isChristmasPath(pathname) {
	return pathname === "/christmas" || pathname.endsWith("/christmas")
}

export function SiteChrome({ children }) {
	const pathname = usePathname() || ""
	if (isChristmasPath(pathname)) return children
	return (
		<>
			<TopBar />
			{children}
			<Footer />
		</>
	)
}
