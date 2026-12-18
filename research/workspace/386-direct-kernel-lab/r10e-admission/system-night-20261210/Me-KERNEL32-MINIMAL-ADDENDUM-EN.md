# Addendum: minimal KERNEL32 native-body restoration

Me-KERNEL32-minimal-native-window-recipe.json describes a smaller proposal than replacing the DLL: four code windows totaling26 bytes and the checksum field update.28 byte values change. The in-memory-only result has SHA256 e3dc3d92a2c1ccb98da22c8eb2cbd45d130444017a9b4b1ab32aa9bfde09dd88. No candidate DLL or new ISO was written.

File size, sections, permissions, PE directories, SizeOfImage, resources and every original helper remain unchanged. Helpers stay occupied and are not certified free or obsolete. Four public native-path detours would be removed while their targets remain available. The six original post-jump NOP bytes were unexecuted; they are not counted as saved cycles.

CPU identification and GetSystemInfo lie outside these four windows. The original initializer, pointer cells and GetWinFlags selection are byte-identical. Correct WF_CPU386 already selects slow public routes, so no per-operation Am386 benefit is assumed. Native-route capability assumptions still require validation; wrong-classification negatives are retained.

Local controls cover normal states and RW/RO/absent targets. They do not certify Windows recovery: current atomic-operation PCs lie in helpers and would return to their original addresses. Private-selector-stack fault differences were also preserved. Fewer instructions alone do not admit the change.

Full stock restoration remains a separate option. It could recover4096 file/image virtual bytes but additionally changes .rsrc permissions and removes helpers, requiring reference and loader contracts. The minimal recipe recovers no file bytes and establishes no resident-working-set reduction.

Isolated selector timing excludes complete API dispatch. CompareExchange-worker timing excludes its gateway and Windows paging. Actual Windows invocation counts are required for accumulated gains. Strict references and R6e ISOs remain unchanged.
