package ddos_syn.networks;

import inet.networklayer.configurator.ipv4.IPv4NetworkConfigurator;
import inet.node.inet.Router;
import inet.node.inet.StandardHost;

network SynFloodNetwork
{
    submodules:
        configurator: IPv4NetworkConfigurator { }
        router: Router { @display("p=300,200"); }
        server: StandardHost {
            @display("p=500,200");
            numApps = 1;
            app[0].typename = "GuardedTcpMonitor";
        }
        client: StandardHost {
            @display("p=100,300");
            numApps = 1;
            app[0].typename = "TcpBasicClientApp";
        }
        attacker: StandardHost {
            @display("p=100,100");
            numApps = 1;
            app[0].typename = "RawTcpSynGenerator";
        }
    connections allowunconnected:
        client.pppg++ <--> EthernetCable <--> router.pppg++;
        attacker.pppg++ <--> EthernetCable <--> router.pppg++;
        router.pppg++ <--> EthernetCable <--> server.pppg++;
}
