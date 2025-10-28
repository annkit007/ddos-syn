simple RawTcpSynGenerator like inet.applications.tcpapp.TcpApp
{
    parameters:
        string targetAddress;
        int attackRate = default(1000);
        bool spoofing = default(false);
}
