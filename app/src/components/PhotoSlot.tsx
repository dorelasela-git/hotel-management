import { useState } from 'react'

interface PhotoSlotProps {
  /** Path under /public, e.g. /images/hero.jpg */
  src: string
  alt: string
  /** Shown in place of the photo until the file exists */
  label: string
  className?: string
}

/**
 * Shows a photo from `src`. If the file is missing, shows a neutral
 * placeholder box with `label` describing the photo still needed.
 */
export function PhotoSlot({ src, alt, label, className = '' }: PhotoSlotProps) {
  const [missing, setMissing] = useState(false)

  if (missing) {
    return (
      <div className={`photo-slot ${className}`} role="img" aria-label={label}>
        <span className="photo-slot-label">{label}</span>
      </div>
    )
  }

  return (
    <img
      className={`photo-slot-img ${className}`}
      src={src}
      alt={alt}
      onError={() => setMissing(true)}
    />
  )
}
