# FE, SE and Me VGA.DRV

Six files were reviewed: runtime and MINI in each OS. Sixty-three sites per runtime file were changed; MINI was not changed. Eleven other decoded candidates remain unchanged because AF reaches a call/return or boundaries/flow are unproved.

The same-length SHL reg,1 to ADD reg,reg transform preserves the value, parent-register portions and CF/OF/SF/ZF/PF. SHL leaves AF undefined; safe_AF requires a defined overwrite before any observation. All known successors are followed, including branches; an unobserved cycle does not consume AF. Unknown boundaries, calls and returns stop the proof. Loader fields and known overlapping entries are excluded.

analysis.json records decisions and AF-killing instructions. build.json identifies 189 applied sites with bytes, segment/file offsets and hashes. tests.json contains 136,302 opcode inputs and 1,024 actual four-doubling/SBB carry-chain cases, plus the LAHF negative control. These are not complete GDI/VGA invocations.

File sizes, video memory/port accesses, exports, fixups and NE checksum fields remain unchanged. Source-cabinet filtering prevents substituting runtime VGA for MINI. No direct CS-prefixed writes were observed in the reviewed decoded flow; that does not exclude every indirectly generated/self-modified path.

The 386 manual lists 3 versus 2 clocks for these register forms. There is no measured desktop/FPS gain, and the change applies only when this driver is used. Full graphics validation in 86Box remains outstanding. See [R5](../README-EN.md) and the [Intel manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf).
