# Copyright 2027 Paul Maddern (paul@arcadegeek.co.uk)
SNAPSHOT = TheWildBunch.z80
T2S = thewildbunch.t2s

MK = $(SKOOLKIT_HOME)/tools/disassembly.mk
ifeq ($(wildcard $(MK)),)
	$(error $(MK): file not found)
endif
include $(MK)
