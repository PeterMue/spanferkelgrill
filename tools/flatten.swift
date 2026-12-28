// Puts transparent guide pictures on a light background: flatten <out folder> <png>...
import AppKit
let a = CommandLine.arguments
for f in a.dropFirst(2) {
    guard let d = NSData(contentsOfFile: f), let r = NSBitmapImageRep(data: d as Data), let img = r.cgImage else { print("cannot read \(f)"); exit(1) }
    let w = 1200, h = 1200 * img.height / img.width
    let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    c.interpolationQuality = .high
    c.setFillColor(CGColor(srgbRed: 0.957, green: 0.961, blue: 0.965, alpha: 1)); c.fill(CGRect(x: 0, y: 0, width: w, height: h)); c.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
    let o = NSBitmapImageRep(cgImage: c.makeImage()!).representation(using: .jpeg, properties: [.compressionFactor: 0.85])!
    let n = ((f as NSString).lastPathComponent as NSString).deletingPathExtension
    try! o.write(to: URL(fileURLWithPath: a[1] + "/" + n + ".jpg"))
}
