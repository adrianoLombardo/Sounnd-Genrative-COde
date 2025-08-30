import QtQuick 2.15
import QtQuick.Controls 2.15
import "../Theme.qml" as Theme

Item {
    id: root
    property int particleCount: 6
    width: 300
    height: 300
    property real t: 0

    Canvas {
        id: canvas
        anchors.fill: parent
        onPaint: {
            var ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            ctx.strokeStyle = Theme.teal
            ctx.lineWidth = 2
            for (var i = 0; i < root.particleCount; i++) {
                var angle = root.t + i * 2 * Math.PI / root.particleCount
                var x = width/2 + Math.cos(angle) * width * 0.35
                var y = height/2 + Math.sin(angle) * height * 0.35
                ctx.beginPath()
                ctx.arc(x, y, 3, 0, 2*Math.PI)
                ctx.fillStyle = Theme.teal
                ctx.fill()
            }
        }
    }

    Timer {
        interval: 16
        running: true
        repeat: true
        onTriggered: {
            root.t += 0.03
            canvas.requestPaint()
        }
    }
}
