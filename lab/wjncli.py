"""Command dispatcher for WJNscript."""
import sys

def main():
    args=sys.argv[1:]
    if args and args[0] in ('pack','unpack','book','verify'):
        import wjnpacket
        return wjnpacket.cli(args)
    if args[:1]==["print"]:
        import wjnspeech
        return wjnspeech.cli(args[1:])
    if args[:1]==["plan"]:
        import wjnplan
        return wjnplan.cli(args[1:])
    if args[:1]==["batch"]:
        import wjngroup
        return wjngroup.cli(args[1:])
    if args[:1]==["file"]:
        import wjnfile
        return wjnfile.cli(args[1:])
    if args[:1] in (["bundle"],["capacity"]):
        import wjnbundle
        return (wjnbundle.cli if args[0]=="bundle" else wjnbundle.capacity)(args[1:])
    if args[:1]==["explain"]:
        import wjnprint
        return wjnprint.cli(args[1:])
    if args[:1]==["relay"]:
        import wjnprint
        return wjnprint.submit(args[1:])
    if args[:1] in (["resolve"],["observe"]):
        import wjnresolve
        return wjnresolve.cli(args)
    if args==["talk"]:
        from wjntalk import TEXT
        print(TEXT)
        return 0
    if args[:1]==["read"]:
        import wjnread
        return wjnread.cli(args[1:])
    if args[:1]==["audit"]:
        import wjnaudit
        return wjnaudit.cli(args[1:])
    if args[:1]==["ledger"]:
        import wjnledger
        return wjnledger.cli(args[1:])
    if args[:1] in (["-h"],["--help"]):
        print("wjnscript book | pack SOURCE | unpack PACKET | verify PACKET RECEIPT")
        print("wjnscript print JOURNAL [--side source|wire|received] [--number N]")
        print("wjnscript plan EVENTS [--delay N] [--multiple]")
        print("wjnscript batch MANIFEST PRIVATE-SHEET --log LOG")
        print("wjnscript file MANIFEST PRIVATE-SHEET --log LOG")
        print("wjnscript bundle MANIFEST --log LOG | bundle LOG --section N")
        print("wjnscript capacity OLD.csv NEW.csv LIMIT")
        print("wjnscript relay PACKETS --log OUTPUT | explain LOG")
        print("wjnscript resolve FORM --log OUTPUT | observe OLD NEW RESULT")
        print("wjnscript talk   print the instruction for agents")
        print("wjnscript read FILE (--lines FIRST-LAST | --edit)")
        print("wjnscript audit FILE [--task QUESTION] [--stats]")
        print("wjnscript ledger FILE       keep exceptions and omit repetitive runs")
        print("wjnscript focus FILE --task QUESTION")
        print("wjnscript focus FILE --task-file FILE")
    import wjnscript
    return wjnscript.main()

if __name__=="__main__":
    sys.exit(main())
