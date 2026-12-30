#include "postgres.h"
#include "fmgr.h"
#include "utils/builtins.h"

PG_MODULE_MAGIC;
PG_FUNCTION_INFO_V1(hello);

Datum
hello(PG_FUNCTION_ARGS)
{
    char *name = text_to_cstring(PG_GETARG_TEXT_PP(0));
    char *greeting = psprintf("Hello, %s!", name);

    PG_RETURN_TEXT_P(cstring_to_text(greeting));
}
