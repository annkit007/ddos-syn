#include "inet/common/INETDefs.h"
#include "inet/applications/base/ApplicationBase.h"
#include "inet/networklayer/common/L3AddressResolver.h"
#include "inet/transportlayer/contract/tcp/TcpCommand_m.h"

using namespace inet;

class RawTcpSynGenerator : public ApplicationBase
{
  protected:
    L3Address targetAddress;
    int attackRate;
    bool spoofing;
    cMessage *sendTimer = nullptr;

  protected:
    virtual void initialize(int stage) override {
        ApplicationBase::initialize(stage);
        if (stage == INITSTAGE_LOCAL) {
            attackRate = par("attackRate");
            spoofing = par("spoofing");
            sendTimer = new cMessage("sendTimer");
        }
    }

    virtual void handleMessageWhenUp(cMessage *msg) override {
        if (msg == sendTimer) {
            sendSyn();
            scheduleAt(simTime() + SimTime(1.0 / attackRate), sendTimer);
        }
    }

    virtual void sendSyn() {
        auto connId = getEnvir()->getUniqueNumber();
        auto *openCmd = new TcpOpenCommand();
        openCmd->setLocalAddr(L3Address());
        openCmd->setRemoteAddr(targetAddress);
        openCmd->setRemotePort(80);
        send(openCmd, "tcpOut");
    }

    virtual void handleStartOperation(LifecycleOperation *operation) override {
        L3AddressResolver().tryResolve(par("targetAddress").stringValue(), targetAddress);
        scheduleAt(simTime(), sendTimer);
    }

    virtual void handleStopOperation(LifecycleOperation *operation) override {
        cancelAndDelete(sendTimer);
    }
};

Define_Module(RawTcpSynGenerator);
