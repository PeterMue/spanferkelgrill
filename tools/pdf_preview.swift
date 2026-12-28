import PDFKit
let a=CommandLine.arguments, d=PDFDocument(url:URL(fileURLWithPath:a[1]))!
for i in 0..<d.pageCount { let p=d.page(at:i)!
 print("=== PAGE \(i+1)"); print(p.string ?? "")
 let b=p.bounds(for:.mediaBox), k=1300/max(b.width,b.height)
 let im=p.thumbnail(of:CGSize(width:b.width*k,height:b.height*k),for:.mediaBox)
 let r=NSBitmapImageRep(data:im.tiffRepresentation!)!
 try! r.representation(using:.jpeg,properties:[:])!.write(to:URL(fileURLWithPath:a[2]+"/p\(i+1).jpg")) }
