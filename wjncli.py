"""Command dispatcher for WJNscript."""
import sys

def main():
    args=sys.argv[1:]
    if args[:1]==["audit"]:
        import wjnaudit
        return wjnaudit.cli(args[1:])
    if args[:1]==["ledger"]:
        import wjnledger
        return wjnledger.cli(args[1:])
    if args[:1] in (["-h"],["--help"]):
        print("wjnscript audit FILE [--task QUESTION] [--stats]")
        print("wjnscript ledger FILE       keep exceptions and omit repetitive runs")
        print("wjnscript focus FILE --task QUESTION")
        print("wjnscript focus FILE --task-file FILE")
    import wjnscript
    return wjnscript.main()

if __name__=="__main__":
    sys.exit(main())
