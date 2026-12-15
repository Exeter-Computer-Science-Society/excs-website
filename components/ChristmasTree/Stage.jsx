"use client"

import { useEffect } from "react"
import Link from "next/link"
import { ChristmasTree } from "@/components/ChristmasTree"

export function ChristmasStage() {
	useEffect(() => {
		const previous = document.body.style.overflow
		document.body.style.overflow = "hidden"
		return () => {
			document.body.style.overflow = previous
		}
	}, [])

	return (
		<main className="xmas-stage" aria-label="Merry Christmas from the Exeter Computer Science Society">
			<h1 className="sr-only">Merry Christmas from the Exeter Computer Science Society</h1>
			<Link href="/" className="xmas-back">
				← EXCS
			</Link>
			<ChristmasTree variant="stage" />
		</main>
	)
}
