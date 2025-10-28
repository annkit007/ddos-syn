#include "inet/common/INETDefs.h"
#include "inet/applications/base/ApplicationBase.h"
#include <unordered_map>

using namespace inet;

class GuardedTcpMonitor : public ApplicationBase
{
  protected:
    cMessage *checkTimer = nullptr;
    std::unordered_map<std::string, int> synCount;

    virtual void initialize(int stage) override {
        ApplicationBase::initialize(stage);
        if (stage == INITSTAGE_LOCAL)
            checkTimer = new cMessage("checkTimer");
    }

    virtual void handleMessageWhenUp(cMessage *msg) override {
        if (msg == checkTimer) {
            for (auto &entry : synCount)
                EV_INFO << "SYNs from " << entry.first << ": " << entry.second << endl;
            synCount.clear();
            scheduleAt(simTime() + SimTime(1), checkTimer);
        }
    }

    virtual void handleStartOperation(LifecycleOperation *operation) override {
        scheduleAt(simTime() + SimTime(1), checkTimer);
    }
};

Define_Module(GuardedTcpMonitor);
