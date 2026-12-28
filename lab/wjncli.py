"""Command dispatcher for WJNscript."""
import sys
def main():
    if sys.argv[1:2]==["ledger"]:
        import wjnledger
        return wjnledger.cli(sys.argv[2:])
    if sys.argv[1:2] in (["-h"],["--help"]):
        print("wjnscript ledger FILE       keep exceptions and omit repetitive runs")
        print("wjnscript focus FILE --task QUESTION")
        print("wjnscript focus FILE --task-file FILE")
    import wjnscript
    return wjnscript.main()
if __name__=="__main__":sys.exit(main())
