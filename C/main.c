#include "test.h"
#include "ui.h"

#define _CRT_SECURE_NO_WARNINGS
#define _CRTDBG_MAP_ALLOC
#include <stdio.h>
#include <stdlib.h>
#if defined (_WIN32) && defined(_DEBUG)
	#include <crtdbg.h>
#endif

int main() {
	run_tests();
	run();

	#if defined (_WIN32) && defined(_DEBUG)
		if (_CrtDumpMemoryLeaks() == 1)
			printf("Memory leak");
		else
			printf("ok");
	#endif

	return 0;
}