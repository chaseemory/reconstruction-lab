// s4, slide::<4,true>
   29d80: 3cdd039c     	ldur	q28, [x28, #-0x30]
   29d84: 4fdc1313     	fmla	v19.2d, v24.2d, v28.d[0]
   29d88: 8b0913c0     	add	x0, x30, x9, lsl #4
   29d8c: fc5e039d     	ldur	d29, [x28, #-0x20]
   29d90: 4fdd1311     	fmla	v17.2d, v24.2d, v29.d[0]
   29d94: 3dc0023a     	ldr	q26, [x17]
   29d98: 4e7ad71e     	fadd	v30.2d, v24.2d, v26.2d
   29d9c: 4fdc1330     	fmla	v16.2d, v25.2d, v28.d[0]
   29da0: 4fdd1326     	fmla	v6.2d, v25.2d, v29.d[0]
   29da4: 4fdd1353     	fmla	v19.2d, v26.2d, v29.d[0]
   29da8: 4e76d738     	fadd	v24.2d, v25.2d, v22.2d
   29dac: 4fdc1351     	fmla	v17.2d, v26.2d, v28.d[0]
   29db0: 4fdc1b07     	fmla	v7.2d, v24.2d, v28.d[1]
   29db4: 4fdc12e5     	fmla	v5.2d, v23.2d, v28.d[0]
   29db8: 4fdd12d0     	fmla	v16.2d, v22.2d, v29.d[0]
   29dbc: 4e75d6f8     	fadd	v24.2d, v23.2d, v21.2d
   29dc0: 4fdc12c6     	fmla	v6.2d, v22.2d, v28.d[0]
   29dc4: 4fdd12e3     	fmla	v3.2d, v23.2d, v29.d[0]
   29dc8: 4fdc1b04     	fmla	v4.2d, v24.2d, v28.d[1]
   29dcc: 4fdd12a5     	fmla	v5.2d, v21.2d, v29.d[0]
   29dd0: ad42601b     	ldp	q27, q24, [x0, #0x40]
   29dd4: 4fdc12a3     	fmla	v3.2d, v21.2d, v28.d[0]
   29dd8: 4fdc1362     	fmla	v2.2d, v27.2d, v28.d[0]
   29ddc: 4fdd1360     	fmla	v0.2d, v27.2d, v29.d[0]
   29de0: 4fdc1bd2     	fmla	v18.2d, v30.2d, v28.d[1]
   29de4: 4e74d77e     	fadd	v30.2d, v27.2d, v20.2d
   29de8: 4fdd1282     	fmla	v2.2d, v20.2d, v29.d[0]
   29dec: 4fdc1280     	fmla	v0.2d, v20.2d, v28.d[0]
   29df0: 3cfa7bd4     	ldr	q20, [x30, x26, lsl #4]
   29df4: 3cde839d     	ldur	q29, [x28, #-0x18]
   29df8: fc5f839f     	ldur	d31, [x28, #-0x8]
   29dfc: 4fdc1bc1     	fmla	v1.2d, v30.2d, v28.d[1]
   29e00: 4fdd1333     	fmla	v19.2d, v25.2d, v29.d[0]
   29e04: 4fdf1331     	fmla	v17.2d, v25.2d, v31.d[0]
   29e08: 4fdd12f0     	fmla	v16.2d, v23.2d, v29.d[0]
   29e0c: 4e7ad6fc     	fadd	v28.2d, v23.2d, v26.2d
   29e10: 4fdf12e6     	fmla	v6.2d, v23.2d, v31.d[0]
   29e14: 4fdd1b87     	fmla	v7.2d, v28.2d, v29.d[1]
   29e18: 4fdd1365     	fmla	v5.2d, v27.2d, v29.d[0]
   29e1c: 4fdf1293     	fmla	v19.2d, v20.2d, v31.d[0]
   29e20: 4e76d77c     	fadd	v28.2d, v27.2d, v22.2d
   29e24: 4fdd1291     	fmla	v17.2d, v20.2d, v29.d[0]
   29e28: 4fdf1363     	fmla	v3.2d, v27.2d, v31.d[0]
   29e2c: 4e74d739     	fadd	v25.2d, v25.2d, v20.2d
   29e30: 4fdd1b84     	fmla	v4.2d, v28.2d, v29.d[1]
   29e34: 4fdd1302     	fmla	v2.2d, v24.2d, v29.d[0]
   29e38: 4fdf1350     	fmla	v16.2d, v26.2d, v31.d[0]
   29e3c: 4e75d71c     	fadd	v28.2d, v24.2d, v21.2d
   29e40: 4fdd1346     	fmla	v6.2d, v26.2d, v29.d[0]
   29e44: 4fdf1300     	fmla	v0.2d, v24.2d, v31.d[0]
   29e48: 4fdd1b81     	fmla	v1.2d, v28.2d, v29.d[1]
   29e4c: 4fdf12a2     	fmla	v2.2d, v21.2d, v31.d[0]
   29e50: d27fe931     	eor	x17, x9, #0xffffffffffffffe
   29e54: 8b110151     	add	x17, x10, x17
   29e58: 4fdd12a0     	fmla	v0.2d, v21.2d, v29.d[0]
   29e5c: 3cf17835     	ldr	q21, [x1, x17, lsl #4]
   29e60: 4fdf12c5     	fmla	v5.2d, v22.2d, v31.d[0]
   29e64: 3dc0039c     	ldr	q28, [x28]
   29e68: fd400b9e     	ldr	d30, [x28, #0x10]
   29e6c: 4fdd12c3     	fmla	v3.2d, v22.2d, v29.d[0]
   29e70: 4fdc12f3     	fmla	v19.2d, v23.2d, v28.d[0]
   29e74: 4fde12f1     	fmla	v17.2d, v23.2d, v30.d[0]
   29e78: 4fdd1b32     	fmla	v18.2d, v25.2d, v29.d[1]
   29e7c: 4fdc1370     	fmla	v16.2d, v27.2d, v28.d[0]
   29e80: 4fde1366     	fmla	v6.2d, v27.2d, v30.d[0]
   29e84: 4fde12b3     	fmla	v19.2d, v21.2d, v30.d[0]
   29e88: 4e74d779     	fadd	v25.2d, v27.2d, v20.2d
   29e8c: 4fdc12b1     	fmla	v17.2d, v21.2d, v28.d[0]
   29e90: 4fdc1b27     	fmla	v7.2d, v25.2d, v28.d[1]
   29e94: 4e75d6ff     	fadd	v31.2d, v23.2d, v21.2d
   29e98: 4fdc1305     	fmla	v5.2d, v24.2d, v28.d[0]
   29e9c: 4fde1303     	fmla	v3.2d, v24.2d, v30.d[0]
   29ea0: 4fde1290     	fmla	v16.2d, v20.2d, v30.d[0]
   29ea4: 4e7ad717     	fadd	v23.2d, v24.2d, v26.2d
   29ea8: 4fdc1286     	fmla	v6.2d, v20.2d, v28.d[0]
   29eac: 4fdc1ae4     	fmla	v4.2d, v23.2d, v28.d[1]
   29eb0: ad435c19     	ldp	q25, q23, [x0, #0x60]
   29eb4: 4fdc1322     	fmla	v2.2d, v25.2d, v28.d[0]
   29eb8: 4fde1320     	fmla	v0.2d, v25.2d, v30.d[0]
   29ebc: 4fde1345     	fmla	v5.2d, v26.2d, v30.d[0]
   29ec0: 4e76d728     	fadd	v8.2d, v25.2d, v22.2d
   29ec4: 4fde12c2     	fmla	v2.2d, v22.2d, v30.d[0]
   29ec8: d27ef931     	eor	x17, x9, #0xfffffffffffffffd
   29ecc: 8b110151     	add	x17, x10, x17
   29ed0: 4fdc12c0     	fmla	v0.2d, v22.2d, v28.d[0]
   29ed4: 3cf17836     	ldr	q22, [x1, x17, lsl #4]
   29ed8: 4fdc1343     	fmla	v3.2d, v26.2d, v28.d[0]
   29edc: 3cc1839d     	ldur	q29, [x28, #0x18]
   29ee0: fd40179e     	ldr	d30, [x28, #0x28]
   29ee4: 4fdd1373     	fmla	v19.2d, v27.2d, v29.d[0]
   29ee8: 4fde1371     	fmla	v17.2d, v27.2d, v30.d[0]
   29eec: 4fdd1310     	fmla	v16.2d, v24.2d, v29.d[0]
   29ef0: 4fdc1bf2     	fmla	v18.2d, v31.2d, v28.d[1]
   29ef4: 4e75d71f     	fadd	v31.2d, v24.2d, v21.2d
   29ef8: 4fdc1901     	fmla	v1.2d, v8.2d, v28.d[1]
   29efc: 4fde1306     	fmla	v6.2d, v24.2d, v30.d[0]
   29f00: 4fdd1be7     	fmla	v7.2d, v31.2d, v29.d[1]
   29f04: 4fde12b0     	fmla	v16.2d, v21.2d, v30.d[0]
   29f08: 4fdd1325     	fmla	v5.2d, v25.2d, v29.d[0]
   29f0c: 4fde1323     	fmla	v3.2d, v25.2d, v30.d[0]
   29f10: 4fdd12a6     	fmla	v6.2d, v21.2d, v29.d[0]
   29f14: 4e74d73c     	fadd	v28.2d, v25.2d, v20.2d
   29f18: 4fde1285     	fmla	v5.2d, v20.2d, v30.d[0]
   29f1c: 4fdd1283     	fmla	v3.2d, v20.2d, v29.d[0]
   29f20: 4fdd1b84     	fmla	v4.2d, v28.2d, v29.d[1]
   29f24: 4fde12d3     	fmla	v19.2d, v22.2d, v30.d[0]
   29f28: 4fdd12e2     	fmla	v2.2d, v23.2d, v29.d[0]
   29f2c: 4e76d77b     	fadd	v27.2d, v27.2d, v22.2d
   29f30: 4e7ad6fc     	fadd	v28.2d, v23.2d, v26.2d
   29f34: 4fdd12d1     	fmla	v17.2d, v22.2d, v29.d[0]
   29f38: 4fde12e0     	fmla	v0.2d, v23.2d, v30.d[0]
   29f3c: d27ee531     	eor	x17, x9, #0xffffffffffffffc
   29f40: 4fde1342     	fmla	v2.2d, v26.2d, v30.d[0]
   29f44: 8b110151     	add	x17, x10, x17
   29f48: 8b111031     	add	x17, x1, x17, lsl #4
   29f4c: 4fdd1340     	fmla	v0.2d, v26.2d, v29.d[0]
   29f50: 91001129     	add	x9, x9, #0x4
   29f54: 9101839c     	add	x28, x28, #0x60
   29f58: 4fdd1b72     	fmla	v18.2d, v27.2d, v29.d[1]
   29f5c: eb09037f     	cmp	x27, x9
   29f60: 4fdd1b81     	fmla	v1.2d, v28.2d, v29.d[1]
   29f64: d100135a     	sub	x26, x26, #0x4
   29f68: 54fff0c1     	b.ne	0x29d80 <<review_kernels::kernel::Bank>::slide::<4, true>+0x1c0>
// sd4, inlined in K::run
   35730: 3d800bfd     	str	q29, [sp, #0x20]
   35734: 4e6bd59d     	fadd	v29.2d, v12.2d, v11.2d
   35738: 3cdd0308     	ldur	q8, [x24, #-0x30]
   3573c: 4eebd58c     	fsub	v12.2d, v12.2d, v11.2d
   35740: 4fc81993     	fmla	v19.2d, v12.2d, v8.d[1]
   35744: fc5e030c     	ldur	d12, [x24, #-0x20]
   35748: 4fc813b4     	fmla	v20.2d, v29.2d, v8.d[0]
   3574c: 4fcc13b2     	fmla	v18.2d, v29.2d, v12.d[0]
   35750: 4fc81950     	fmla	v16.2d, v10.2d, v8.d[1]
   35754: 4fc811f1     	fmla	v17.2d, v15.2d, v8.d[0]
   35758: 4fcc11e7     	fmla	v7.2d, v15.2d, v12.d[0]
   3575c: 4ef6d77d     	fsub	v29.2d, v27.2d, v22.2d
   35760: 4fc81ba5     	fmla	v5.2d, v29.2d, v8.d[1]
   35764: 4e7bd6dd     	fadd	v29.2d, v22.2d, v27.2d
   35768: 4fc813a6     	fmla	v6.2d, v29.2d, v8.d[0]
   3576c: 4fcc13a4     	fmla	v4.2d, v29.2d, v12.d[0]
   35770: 4ef5d73d     	fsub	v29.2d, v25.2d, v21.2d
   35774: 4fc81ba2     	fmla	v2.2d, v29.2d, v8.d[1]
   35778: 4e79d6bd     	fadd	v29.2d, v21.2d, v25.2d
   3577c: 4fc813a3     	fmla	v3.2d, v29.2d, v8.d[0]
   35780: 3cf67ab5     	ldr	q21, [x21, x22, lsl #4]
   35784: 4fcc13a1     	fmla	v1.2d, v29.2d, v12.d[0]
   35788: 4ef5d7fd     	fsub	v29.2d, v31.2d, v21.2d
   3578c: 3cde8308     	ldur	q8, [x24, #-0x18]
   35790: 4fc81bb3     	fmla	v19.2d, v29.2d, v8.d[1]
   35794: fc5f831d     	ldur	d29, [x24, #-0x8]
   35798: 4e75d7ff     	fadd	v31.2d, v31.2d, v21.2d
   3579c: 4fc813f4     	fmla	v20.2d, v31.2d, v8.d[0]
   357a0: 4fdd13f2     	fmla	v18.2d, v31.2d, v29.d[0]
   357a4: 4fc819d0     	fmla	v16.2d, v14.2d, v8.d[1]
   357a8: 4fc811b1     	fmla	v17.2d, v13.2d, v8.d[0]
   357ac: 4fdd11a7     	fmla	v7.2d, v13.2d, v29.d[0]
   357b0: 4e79d71f     	fadd	v31.2d, v24.2d, v25.2d
   357b4: 4ef8d738     	fsub	v24.2d, v25.2d, v24.2d
   357b8: 4fc813e6     	fmla	v6.2d, v31.2d, v8.d[0]
   357bc: 4fc81b05     	fmla	v5.2d, v24.2d, v8.d[1]
   357c0: 4e77d6d8     	fadd	v24.2d, v22.2d, v23.2d
   357c4: 4fdd13e4     	fmla	v4.2d, v31.2d, v29.d[0]
   357c8: 4ef6d6f6     	fsub	v22.2d, v23.2d, v22.2d
   357cc: 4fc81303     	fmla	v3.2d, v24.2d, v8.d[0]
   357d0: 4fc81ac2     	fmla	v2.2d, v22.2d, v8.d[1]
   357d4: d27fe919     	eor	x25, x8, #0xffffffffffffffe
   357d8: 8b090339     	add	x25, x25, x9
   357dc: 3cf97876     	ldr	q22, [x3, x25, lsl #4]
   357e0: 4fdd1301     	fmla	v1.2d, v24.2d, v29.d[0]
   357e4: 4e76d778     	fadd	v24.2d, v27.2d, v22.2d
   357e8: 3dc0031d     	ldr	q29, [x24]
   357ec: 4ef6d77b     	fsub	v27.2d, v27.2d, v22.2d
   357f0: fd400b1f     	ldr	d31, [x24, #0x10]
   357f4: 4fdd1314     	fmla	v20.2d, v24.2d, v29.d[0]
   357f8: 4fdd1b73     	fmla	v19.2d, v27.2d, v29.d[1]
   357fc: 4fdf1312     	fmla	v18.2d, v24.2d, v31.d[0]
   35800: 4e75d738     	fadd	v24.2d, v25.2d, v21.2d
   35804: 4ef5d73b     	fsub	v27.2d, v25.2d, v21.2d
   35808: 4fdd1311     	fmla	v17.2d, v24.2d, v29.d[0]
   3580c: 4fdd1b70     	fmla	v16.2d, v27.2d, v29.d[1]
   35810: 4e77d57b     	fadd	v27.2d, v11.2d, v23.2d
   35814: 4fdf1307     	fmla	v7.2d, v24.2d, v31.d[0]
   35818: 4eebd6f8     	fsub	v24.2d, v23.2d, v11.2d
   3581c: 4fdd1b05     	fmla	v5.2d, v24.2d, v29.d[1]
   35820: 4fdd1366     	fmla	v6.2d, v27.2d, v29.d[0]
   35824: 4fdf1364     	fmla	v4.2d, v27.2d, v31.d[0]
   35828: 4fdd1123     	fmla	v3.2d, v9.2d, v29.d[0]
   3582c: 4fdd1802     	fmla	v2.2d, v0.2d, v29.d[1]
   35830: d27ef919     	eor	x25, x8, #0xfffffffffffffffd
   35834: 8b090339     	add	x25, x25, x9
   35838: 3cf97878     	ldr	q24, [x3, x25, lsl #4]
   3583c: 4fdf1121     	fmla	v1.2d, v9.2d, v31.d[0]
   35840: 4e78d720     	fadd	v0.2d, v25.2d, v24.2d
   35844: 3cc1831b     	ldur	q27, [x24, #0x18]
   35848: 4ef8d739     	fsub	v25.2d, v25.2d, v24.2d
   3584c: fd40171d     	ldr	d29, [x24, #0x28]
   35850: 4fdb1014     	fmla	v20.2d, v0.2d, v27.d[0]
   35854: 4fdb1b33     	fmla	v19.2d, v25.2d, v27.d[1]
   35858: 4fdd1012     	fmla	v18.2d, v0.2d, v29.d[0]
   3585c: 4e76d6e0     	fadd	v0.2d, v23.2d, v22.2d
   35860: 4ef6d6f9     	fsub	v25.2d, v23.2d, v22.2d
   35864: 4fdb1011     	fmla	v17.2d, v0.2d, v27.d[0]
   35868: 4fdb1b30     	fmla	v16.2d, v25.2d, v27.d[1]
   3586c: 4e7ad6b9     	fadd	v25.2d, v21.2d, v26.2d
   35870: 4fdd1007     	fmla	v7.2d, v0.2d, v29.d[0]
   35874: 4ef5d740     	fsub	v0.2d, v26.2d, v21.2d
   35878: 4fdb1805     	fmla	v5.2d, v0.2d, v27.d[1]
   3587c: 4fdb1326     	fmla	v6.2d, v25.2d, v27.d[0]
   35880: 4fdd1324     	fmla	v4.2d, v25.2d, v29.d[0]
   35884: ad4103f9     	ldp	q25, q0, [sp, #0x20]
   35888: 4fdb1802     	fmla	v2.2d, v0.2d, v27.d[1]
   3588c: 4fdb13c3     	fmla	v3.2d, v30.2d, v27.d[0]
   35890: 4fdd13c1     	fmla	v1.2d, v30.2d, v29.d[0]
   35894: 91018318     	add	x24, x24, #0x60
   35898: d27ee519     	eor	x25, x8, #0xffffffffffffffc
   3589c: 8b090339     	add	x25, x25, x9
   358a0: 91001108     	add	x8, x8, #0x4
   358a4: 910102f7     	add	x23, x23, #0x40
   358a8: d10012d6     	sub	x22, x22, #0x4
   358ac: eb08027f     	cmp	x19, x8
   358b0: 4ebc1f9b     	mov	v27.16b, v28.16b
   358b4: 8b191079     	add	x25, x3, x25, lsl #4
   358b8: 4eba1f5f     	mov	v31.16b, v26.16b
   358bc: 4eb71eec     	mov	v12.16b, v23.16b
   358c0: 54000620     	b.eq	0x35984 <<review_kernels::K>::run+0xb34>
   358c4: 8b0801ba     	add	x26, x13, x8
   358c8: 9100175b     	add	x27, x26, #0x5
   358cc: eb04037f     	cmp	x27, x4
   358d0: 54000042     	b.hs	0x358d8 <<review_kernels::K>::run+0xa88>
   358d4: 3cdd02f7     	ldur	q23, [x23, #-0x30]
   358d8: 4e7fd70f     	fadd	v15.2d, v24.2d, v31.2d
   358dc: 91001b5a     	add	x26, x26, #0x6
   358e0: 4ef8d7ea     	fsub	v10.2d, v31.2d, v24.2d
   358e4: eb04035f     	cmp	x26, x4
   358e8: 4eaa1d40     	mov	v0.16b, v10.16b
   358ec: 4eaf1de9     	mov	v9.16b, v15.16b
   358f0: 4ebf1ffa     	mov	v26.16b, v31.16b
   358f4: 54000082     	b.hs	0x35904 <<review_kernels::K>::run+0xab4>
   358f8: 3cde02fa     	ldur	q26, [x23, #-0x20]
   358fc: 4e7ad709     	fadd	v9.2d, v24.2d, v26.2d
   35900: 4ef8d740     	fsub	v0.2d, v26.2d, v24.2d
   35904: 3dc0032b     	ldr	q11, [x25]
   35908: 4e6bd76d     	fadd	v13.2d, v27.2d, v11.2d
   3590c: 8b0801b9     	add	x25, x13, x8
   35910: 91001f3a     	add	x26, x25, #0x7
   35914: 4eebd76e     	fsub	v14.2d, v27.2d, v11.2d
   35918: eb04035f     	cmp	x26, x4
   3591c: 4eae1ddd     	mov	v29.16b, v14.16b
   35920: 4ead1dbe     	mov	v30.16b, v13.16b
   35924: 4ebb1f7c     	mov	v28.16b, v27.16b
   35928: 54000082     	b.hs	0x35938 <<review_kernels::K>::run+0xae8>
   3592c: 3cdf02fc     	ldur	q28, [x23, #-0x10]
   35930: 4e7cd57e     	fadd	v30.2d, v11.2d, v28.2d
   35934: 4eebd79d     	fsub	v29.2d, v28.2d, v11.2d
   35938: 3d800ffd     	str	q29, [sp, #0x30]
   3593c: 91002339     	add	x25, x25, #0x8
   35940: eb04033f     	cmp	x25, x4
   35944: 4eb91f3d     	mov	v29.16b, v25.16b
   35948: 54ffef42     	b.hs	0x35730 <<review_kernels::K>::run+0x8e0>
   3594c: 3dc002fd     	ldr	q29, [x23]
   35950: 17ffff78     	b	0x35730 <<review_kernels::K>::run+0x8e0>
